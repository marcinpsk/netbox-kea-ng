# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""Tests for the conftest URL-resolver bootstrap hook."""

from __future__ import annotations

import ast
import inspect
from unittest.mock import patch

from django.test import SimpleTestCase, TestCase, override_settings

from netbox_kea import display_cache
from netbox_kea.tests.conftest import _prepopulate_url_resolver, _test_database_name
from netbox_kea.tests.kea_stub import queued, stub_kea
from netbox_kea.tests.utils import _make_db_server, with_kea_client_config


class TestPrepopulateUrlResolver(SimpleTestCase):
    """The bootstrap hook must log (not silently swallow) setup failures."""

    def test_failure_is_logged_not_swallowed(self):
        """A resolver-populate error is logged for diagnosability and never propagates."""
        with patch("django.urls.get_resolver", side_effect=RuntimeError("boom")):
            with self.assertLogs("netbox_kea.tests.conftest", level="ERROR") as cm:
                _prepopulate_url_resolver()  # must not raise
        self.assertTrue(
            any("pre-populate" in line.lower() for line in cm.output),
            cm.output,
        )


class TestDatabaseName(SimpleTestCase):
    """The test database selector must default safely and support task isolation."""

    @patch.dict("os.environ", {}, clear=True)
    def test_default_name(self):
        self.assertEqual(_test_database_name(), "test_netbox_kea")

    @patch.dict("os.environ", {"TEST_DB_NAME": "test_netbox_kea_lease_guard"}, clear=True)
    def test_explicit_isolated_name(self):
        self.assertEqual(_test_database_name(), "test_netbox_kea_lease_guard")

    @patch.dict("os.environ", {"TEST_DB_NAME": "netbox"}, clear=True)
    def test_non_test_database_name_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "must start with test_"):
            _test_database_name()


def test_prepopulation_runs_after_db_unblock_not_in_pytest_configure():
    """Regression: the DB-touching resolver population must run in ``django_db_setup``
    (after ``django_db_blocker.unblock()``), not in ``pytest_configure`` where
    pytest-django blocks DB access (``RuntimeError: Database access not allowed``,
    so the bootstrap silently never ran)."""
    from netbox_kea.tests import conftest as cf

    # The invariant is about DB access, not about the hook existing: pytest_configure
    # is also where a worker-count check belongs, and that touches no database.
    if hasattr(cf, "pytest_configure"):
        configure_source = inspect.getsource(cf.pytest_configure)
        assert "_prepopulate_url_resolver" not in configure_source, (
            "prepopulation must not run in pytest_configure (DB is blocked there)"
        )
        assert "setup_databases" not in configure_source, "pytest_configure must not touch the database"
    assert "_prepopulate_url_resolver()" in inspect.getsource(cf.django_db_setup)


@patch.dict("os.environ", {"TEST_DB_NAME": "test_parallel_task", "PYTEST_XDIST_WORKER": "gw2"})
def test_database_name_includes_xdist_worker():
    """Give each xdist worker a private database derived from the task name."""
    assert _test_database_name() == "test_parallel_task_gw2"


class TestPluginCacheHygiene(SimpleTestCase):
    """The autouse cleanup must clear the plugin's keys, and only the plugin's keys."""

    def test_drops_every_plugin_key_and_leaves_others_alone(self):
        from django.core.cache import cache

        from netbox_kea.tests.conftest import _drop_plugin_cache_entries

        plugin_keys = [f"{display_cache.KEY_PREFIX}{rest}" for rest in ("entry:4242:4", "generation:4242:4:records")]
        unrelated = "netbox_kea_unrelated:keep-me"
        for key in (*plugin_keys, unrelated):
            cache.set(key, "sentinel", 300)
        self.addCleanup(cache.delete, unrelated)

        _drop_plugin_cache_entries()

        for key in plugin_keys:
            self.assertIsNone(cache.get(key), key)
        # Scoped cleanup: NetBox's own cached state must survive.
        self.assertEqual(cache.get(unrelated), "sentinel")

    def test_cleanup_is_autouse_so_no_test_base_has_to_opt_in(self):
        from netbox_kea.tests import conftest as cf

        # pytest keeps the fixture options in private attributes, so read the decorator from the source.
        (function,) = [
            node
            for node in ast.parse(inspect.getsource(cf)).body
            if isinstance(node, ast.FunctionDef) and node.name == "_plugin_cache_hygiene"
        ]
        (decorator,) = function.decorator_list
        self.assertIsInstance(decorator, ast.Call)
        self.assertEqual(ast.unparse(decorator.func), "pytest.fixture")
        options = {keyword.arg: ast.literal_eval(keyword.value) for keyword in decorator.keywords}
        self.assertIs(options.pop("autouse", False), True, "the whole point is that no base has to opt in")
        self.assertEqual(options.pop("scope", "function"), "function", "per-test cleanup, not per-class")
        self.assertEqual(options, {})

    @override_settings(CACHES={"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}})
    def test_a_backend_without_delete_pattern_fails_loudly(self):
        """Silently skipping the cleanup would let the cross-test cache leak return."""
        from netbox_kea.tests.conftest import _drop_plugin_cache_entries

        with self.assertRaisesRegex(RuntimeError, "delete_pattern"):
            _drop_plugin_cache_entries()


class TestPluginCacheHygieneReachesDjangoTestCases(TestCase):
    """Django ``TestCase`` is the base every view test uses.

    ``setUpClass`` runs before the function-scoped fixture, so the planted entry proves
    the cleanup ran for this class rather than for some earlier test.
    """

    _PLANTED = f"{display_cache.KEY_PREFIX}entry:4242:4:catalogue:planted"

    @classmethod
    def setUpClass(cls):
        from django.core.cache import cache

        super().setUpClass()
        cache.set(cls._PLANTED, "sentinel", 300)
        # Without this the test passes when the plant never landed, which proves nothing.
        assert cache.get(cls._PLANTED) == "sentinel", "The planted cache entry did not land."

    def test_the_autouse_cleanup_runs_for_a_django_test_case(self):
        from django.core.cache import cache

        self.assertIsNone(
            cache.get(self._PLANTED),
            "The autouse cache cleanup did not run for a Django TestCase; every view base "
            "would then have to clear the plugin cache itself.",
        )


@with_kea_client_config(lease_query_max_unpaged_leases=0)
class TestServerConfigurationCacheHygiene(TestCase):
    def test_cleanup_drops_a_populated_configuration_snapshot(self):
        from netbox_kea import server_configuration
        from netbox_kea.tests.conftest import _drop_plugin_cache_entries

        server = _make_db_server()

        def response(cidr):
            return {
                "result": 0,
                "arguments": {
                    "Dhcp4": {"subnet4": [{"id": 1, "subnet": cidr}]},
                    "hash": cidr,
                },
            }

        with stub_kea({"config-get": queued(response("198.18.1.0/24"), response("198.18.2.0/24"))}) as kea:
            first = server_configuration.display(server, 4)
            _drop_plugin_cache_entries()
            second = server_configuration.display(server, 4)

        self.assertEqual(first.subnets[0].declared_cidr, "198.18.1.0/24")
        self.assertEqual(second.subnets[0].declared_cidr, "198.18.2.0/24")
        self.assertEqual(kea.commands(), ["config-get", "config-get"])

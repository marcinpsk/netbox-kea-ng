# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""Standard NetBox view + REST API coverage for the Server model.

These use NetBox's own test mixins (``ViewTestCases`` / ``APIViewTestCases``) to
exercise the standard CRUD, list, bulk, and REST-API behaviour of the ``Server``
model against the real database, forms, and serializers — including the coverage
the hand-rolled view tests do not assert (object-permission enforcement, the
changelog view, bulk import/edit/delete, and the REST API, which had no mixin
coverage at all).

Server submission adapters check live connectivity on create or a connection change.
Each test answers those checks at the external HTTP boundary. Local model validation
runs without Kea requests.
"""

from __future__ import annotations

from django.test import override_settings
from django.urls import resolve, reverse
from utilities.testing import APIViewTestCases, ViewTestCases, create_tags, post_data

from netbox_kea.models import Server

from .kea_stub import stub_kea
from .utils import _grant, with_kea_client_config

_VERSION_OK = {"result": 0, "arguments": {"extended": "3.2.0"}}


def _server_url(action: str, server: Server) -> str:
    return reverse(f"plugins:netbox_kea:server_{action}", kwargs={"pk": server.pk})


class _ServerGenericTestMixin:
    """Answer submission connectivity checks at the external HTTP boundary.

    The native view mixins validate real forms, serializers and models. Fixtures use
    bulk_create. SQL-query baselines are scoped to the pinned NetBox release.
    """

    def setUp(self):
        super().setUp()
        cm = stub_kea({"version-get": _VERSION_OK})
        cm.__enter__()
        self.addCleanup(cm.__exit__, None, None, None)


@with_kea_client_config(lease_query_max_unpaged_leases=0)
@override_settings(ROOT_URLCONF="netbox_kea.tests.server_generic_urls")
class ServerViewTestCase(_ServerGenericTestMixin, ViewTestCases.PrimaryObjectViewTestCase):
    """Standard object views for Server: get/list/create/edit/delete, changelog, bulk import/edit/delete."""

    model = Server

    @classmethod
    def setUpTestData(cls):
        servers = (
            Server(name="kea-1", ca_url="https://kea1.example.com"),
            Server(name="kea-2", ca_url="https://kea2.example.com"),
            Server(name="kea-3", ca_url="https://kea3.example.com"),
        )
        Server.objects.bulk_create(servers)

        tags = create_tags("Alpha", "Bravo", "Charlie")

        cls.form_data = {
            "name": "kea-new",
            "ca_url": "https://kea-new.example.com",
            "has_control_agent": True,
            "dhcp4": True,
            "dhcp6": True,
            "ssl_verify": True,
            "sync_enabled": True,
            "sync_leases_enabled": True,
            "sync_reservations_enabled": True,
            "sync_prefixes_enabled": True,
            "sync_ip_ranges_enabled": True,
            "persist_config": True,
            "tags": [t.pk for t in tags],
        }

        cls.csv_data = (
            "name,ca_url,dhcp4,dhcp6,has_control_agent",
            "kea-csv-1,https://kea-csv1.example.com,true,true,true",
            "kea-csv-2,https://kea-csv2.example.com,true,true,true",
            "kea-csv-3,https://kea-csv3.example.com,true,true,true",
        )

        cls.csv_update_data = (
            "id,ca_url",
            f"{servers[0].pk},https://updated1.example.com",
            f"{servers[1].pk},https://updated2.example.com",
            f"{servers[2].pk},https://updated3.example.com",
        )

        cls.bulk_edit_data = {
            "has_control_agent": False,
        }

    def test_the_url_alias_names_the_plugin_paths(self):
        """The ``netbox_kea`` alias reverses to the plugin paths, and a request still resolves to the plugin name."""
        server = Server.objects.first()
        self.assertEqual(reverse("netbox_kea:server_list"), reverse("plugins:netbox_kea:server_list"))
        for action in ("edit", "delete", "changelog"):
            with self.subTest(action=action):
                url = reverse(f"netbox_kea:server_{action}", kwargs={"pk": server.pk})
                self.assertEqual(url, _server_url(action, server))
                self.assertEqual(resolve(url).namespace, "plugins:netbox_kea")

    def test_get_object_without_permission(self):
        """The Server access gate answers 404 for a Server that the user may not view (ADR 0016), not NetBox's 403."""
        instance = Server.objects.first()

        self.assertHttpStatus(self.client.get(instance.get_absolute_url()), 404)

    def test_edit_object_without_permission(self):
        """A Server that the user may not view is 404 on the edit route too (ADR 0016)."""
        instance = Server.objects.first()
        url = _server_url("edit", instance)

        self.assertHttpStatus(self.client.get(url), 404)
        self.assertHttpStatus(self.client.post(url, post_data(self.form_data)), 404)

    def test_delete_object_without_permission(self):
        """A Server that the user may not view is 404 on the delete route too (ADR 0016)."""
        instance = Server.objects.first()
        url = _server_url("delete", instance)

        self.assertHttpStatus(self.client.get(url), 404)
        self.assertHttpStatus(self.client.post(url, post_data({"confirm": True})), 404)
        self.assertTrue(Server.objects.filter(pk=instance.pk).exists())

    @override_settings(EXEMPT_VIEW_PERMISSIONS=["*"])
    def test_edit_object_with_constrained_permission(self):
        """A viewable Server outside the change grant is 403, not NetBox's 404 (ADR 0016)."""
        permitted, other = Server.objects.all()[:2]
        _grant([Server], ["change"], user=self.user, constraints={"pk": permitted.pk})

        self.assertHttpStatus(self.client.get(_server_url("edit", permitted)), 200)
        self.assertHttpStatus(self.client.get(_server_url("edit", other)), 403)
        self.assertHttpStatus(self.client.post(_server_url("edit", permitted), post_data(self.form_data)), 302)
        self.assertInstanceEqual(
            Server.objects.get(pk=permitted.pk), self.form_data, exclude=self.validation_excluded_fields
        )
        self.assertHttpStatus(self.client.post(_server_url("edit", other), post_data(self.form_data)), 403)

    @override_settings(EXEMPT_VIEW_PERMISSIONS=["*"])
    def test_delete_object_with_constrained_permission(self):
        """A viewable Server outside the delete grant is 403, not NetBox's 404 (ADR 0016)."""
        permitted, other = Server.objects.all()[:2]
        _grant([Server], ["delete"], user=self.user, constraints={"pk": permitted.pk})

        self.assertHttpStatus(self.client.get(_server_url("delete", permitted)), 200)
        self.assertHttpStatus(self.client.get(_server_url("delete", other)), 403)
        self.assertHttpStatus(self.client.post(_server_url("delete", permitted), post_data({"confirm": True})), 302)
        self.assertFalse(Server.objects.filter(pk=permitted.pk).exists())
        self.assertHttpStatus(self.client.post(_server_url("delete", other), post_data({"confirm": True})), 403)
        self.assertTrue(Server.objects.filter(pk=other.pk).exists())


@with_kea_client_config(lease_query_max_unpaged_leases=0)
class ServerAPITestCase(
    _ServerGenericTestMixin,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    """Standard REST API for Server: detail/list/create/update/delete.

    The individual REST CRUD mixins are composed rather than the bundled
    ``APIViewTestCase`` because the plugin's GraphQL schema uses the legacy
    single-module ``netbox_kea/graphql.py`` layout, so NetBox's ``GraphQLTestCase``
    (which resolves ``netbox_kea.graphql.types.ServerType``) raises
    ``GraphQLTypeNotFound``. Composing the REST mixins keeps this focused on the
    REST API and leaves GraphQL out until the schema moves to the ``graphql/``
    package layout.
    """

    model = Server
    # Plugin API views live under the ``plugins-api:`` namespace (→ ``plugins-api:netbox_kea-api``).
    view_namespace = "plugins-api:netbox_kea"
    brief_fields = ["ca_url", "id", "name", "url"]
    bulk_update_data = {"ssl_verify": False}

    @classmethod
    def setUpTestData(cls):
        servers = (
            Server(name="kea-api-1", ca_url="https://kea-api1.example.com"),
            Server(name="kea-api-2", ca_url="https://kea-api2.example.com"),
            Server(name="kea-api-3", ca_url="https://kea-api3.example.com"),
        )
        Server.objects.bulk_create(servers)

        cls.create_data = [
            {"name": "kea-api-4", "ca_url": "https://kea-api4.example.com"},
            {"name": "kea-api-5", "ca_url": "https://kea-api5.example.com"},
            {"name": "kea-api-6", "ca_url": "https://kea-api6.example.com"},
        ]

# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""The one Snapshot notice rule of ADR 0003, from the rule to the rendered page."""

from typing import Any, cast

import requests
from bs4 import BeautifulSoup
from django.contrib import messages as django_messages
from django.contrib.messages import get_messages
from django.test import override_settings
from django.urls import reverse

from netbox_kea import display_cache, server_configuration, subnet_catalogue
from netbox_kea.forms import NETWORKS_NOT_LOADED
from netbox_kea.kea import KeaException, LeaseQueryPreflightUnavailable, kea_error_message
from netbox_kea.leases import parse_lease_query
from netbox_kea.server_configuration import Diagnostic
from netbox_kea.views.notices import HEADLINES, Notice, ServerNotices, load_snapshot, notice, show_notices

from .kea_stub import (
    _catalogue_responses,
    _res_get,
    _res_page,
    _subnet_list,
    complete_lease,
    lease_page,
    queued,
    stub_kea,
)
from .utils import _ViewTestBase, with_kea_client_config

_IDENTITY_UNAVAILABLE = "Kea subnet identity facts are unavailable."
_INVALID_POOLS = "Kea returned a non-list Pool collection."


def _config4(*subnets: dict, **service: object) -> dict:
    return {
        "result": 0,
        "arguments": {"Dhcp4": {"subnet4": list(subnets), "shared-networks": [], **service}, "hash": "h1"},
    }


def _danger_alerts(response) -> list[tuple[str, list[str]]]:
    """Return the headline and the listed lines of each inline error alert of a Notice."""
    page = BeautifulSoup(response.content, "html.parser")
    return [
        (alert.strong.get_text(), [item.get_text() for item in alert.select("li")])
        for alert in page.select(".alert-danger")
        if alert.strong is not None
    ]


def _page_messages(response) -> list[tuple[int, str]]:
    return [(message.level, str(message)) for message in get_messages(response.wsgi_request)]


_SUBNET = {"id": 1, "subnet": "198.18.0.0/24"}
_COMPLETE = {"subnet4-list": _subnet_list(4, [_SUBNET]), "config-get": _config4(_SUBNET)}
_UNAVAILABLE = {
    "subnet4-list": requests.ConnectionError("identity unavailable"),
    "config-get": requests.ConnectionError("configuration unavailable"),
}
_INCOMPLETE = {
    "subnet4-list": _subnet_list(4, [_SUBNET]),
    "config-get": _config4({**_SUBNET, "pools": "invalid"}),
}


class TestConfigurationSnapshotNotices(_ViewTestBase):
    """The Catalogue and the Server Configuration Snapshot: unavailable, incomplete and complete."""

    def _catalogue(self, responses: dict):
        # The display read caches a usable Catalogue, so each case starts a new cache generation.
        display_cache.rotate_configuration(self.server, 4)
        with stub_kea(responses):
            return subnet_catalogue.display(self.server, 4)

    def _configuration(self, responses: dict):
        with stub_kea(responses):
            return server_configuration.for_verification(self.server, 4)

    def test_each_state_of_each_kind(self):
        cases = (
            ("catalogue", self._catalogue, _UNAVAILABLE, django_messages.ERROR, _IDENTITY_UNAVAILABLE),
            ("catalogue", self._catalogue, _INCOMPLETE, django_messages.WARNING, _INVALID_POOLS),
            ("configuration", self._configuration, _UNAVAILABLE, django_messages.ERROR, None),
            ("configuration", self._configuration, _INCOMPLETE, django_messages.WARNING, _INVALID_POOLS),
        )
        for kind, read, responses, level, message in cases:
            with self.subTest(kind=kind, level=level):
                result = notice(read(responses))
                self.assertIsNotNone(result)
                self.assertEqual((result.kind, result.level), (kind, level))
                if level == django_messages.ERROR:
                    self.assertEqual(result.lines[0], HEADLINES[kind])
                else:
                    self.assertEqual(result.headline, "")
                    self.assertNotIn(HEADLINES[kind], result.lines)
                self.assertIn("Kea configuration facts are unavailable." if message is None else message, result.lines)
        for read in (self._catalogue, self._configuration):
            with self.subTest(read=read.__name__, state="complete"):
                self.assertIsNone(notice(read(_COMPLETE)))

    def test_another_type_is_not_a_snapshot(self):
        with self.assertRaisesRegex(TypeError, "Diagnostic is not a Snapshot"):
            notice(cast(Any, Diagnostic("code", "message", "source")))

    def test_the_configuration_snapshot_answers_the_catalogue_predicate(self):
        self.assertTrue(self._configuration(_UNAVAILABLE).unavailable)
        self.assertFalse(self._configuration(_INCOMPLETE).unavailable)


class TestRecordSnapshotNotices(_ViewTestBase):
    """The Reservation and Lease Snapshot: a raised read goes through the loader, the rest through the rule."""

    def _reservations(self, page: object):
        responses = {**_catalogue_responses(4, 20, "198.18.0.0/24"), "reservation-get-page": page}
        with stub_kea(responses):
            client = self.server.get_client(version=4)
            catalogue = subnet_catalogue.display(self.server, 4)
            return load_snapshot(self.server, "reservation", lambda: client.reservation_page(4, catalogue, limit=2))

    def _leases(self, reply: object):
        with stub_kea({"lease4-get-page": reply}):
            client = self.server.get_client(version=4)
            return load_snapshot(
                self.server, "lease", lambda: client.lease_get_page(4, limit=1, server_id=self.server.pk)
            )

    def test_a_reservation_record_that_cannot_be_read_is_a_warning(self):
        snapshot = self._reservations(_res_page([{"subnet-id": 20, "remote-id": "not native"}]))
        result = notice(snapshot)
        self.assertEqual(
            (result.kind, result.level, len(result.diagnostics)), ("reservation", django_messages.WARNING, 1)
        )
        # The record list of the page shows the diagnostics with their source position.
        self.assertEqual(result.lines, ())

    def test_a_reservation_page_with_more_to_come_gives_no_notice(self):
        hosts = [{"subnet-id": 20, "hw-address": f"aa:bb:cc:dd:ee:0{index}"} for index in range(2)]
        snapshot = self._reservations(_res_page(hosts, next_from=2, next_source=1))
        self.assertIsNotNone(snapshot.next_cursor)
        self.assertIsNone(notice(snapshot))

    def test_a_failed_reservation_read_is_an_unavailable_notice(self):
        hook = kea_error_message(KeaException({"result": 2, "text": "unknown command"}))
        for page, unsupported, unreachable, reply in (
            (requests.ConnectionError("unreachable"), False, True, ""),
            ({"result": 1, "text": "database error"}, False, False, "Kea replied: database error"),
            (["not", "entries"], False, False, ""),
            ({"result": 2, "text": "unknown command"}, True, False, hook),
        ):
            with self.subTest(page=page):
                result = self._reservations(page)
                expected = Notice("reservation", django_messages.ERROR, (), unsupported, unreachable, reply)
                self.assertEqual(result, expected)
                # Kea's answer shows under the headline; a transport or reply failure shows no exception text.
                self.assertEqual(result.lines, tuple(line for line in (HEADLINES["reservation"], reply) if line))

    def test_a_lease_record_that_cannot_be_read_is_a_warning(self):
        broken = complete_lease({"ip-address": "198.18.0.10", "valid-lft": -1})
        with stub_kea({"lease4-get-by-hostname": {"result": 0, "arguments": {"leases": [broken]}}}):
            client = self.server.get_client(version=4)
            snapshot = client.lease_search(
                parse_lease_query(4, "hostname", "host.example.invalid"), server_id=self.server.pk
            )
        result = notice(snapshot)
        self.assertEqual((result.kind, result.level, len(result.diagnostics)), ("lease", django_messages.WARNING, 1))
        self.assertEqual(
            [diagnostic.message for diagnostic in result.diagnostics],
            ["A lease field is outside the range that Kea permits."],
        )

    def test_a_lease_page_with_a_continuation_and_no_diagnostics_gives_no_notice(self):
        snapshot = self._leases(lease_page(complete_lease({"ip-address": "198.18.0.10"})))
        self.assertEqual((snapshot.coverage, str(snapshot.next_cursor)), ("page", "198.18.0.10"))
        self.assertIsNone(notice(snapshot))

    def test_a_complete_lease_snapshot_gives_no_notice(self):
        with stub_kea({"lease4-get-by-hostname": {"result": 3, "arguments": {"leases": []}}}):
            client = self.server.get_client(version=4)
            snapshot = client.lease_search(
                parse_lease_query(4, "hostname", "host.example.invalid"), server_id=self.server.pk
            )
        self.assertTrue(snapshot.complete)
        self.assertIsNone(notice(snapshot))

    def test_a_failed_lease_read_is_an_unavailable_notice(self):
        for reply, unreachable, text in (
            (requests.ReadTimeout("timed out"), True, ""),
            ({"result": 1, "text": "error"}, False, "Kea replied: error"),
            ({"result": 0}, False, ""),
        ):
            with self.subTest(reply=reply):
                self.assertEqual(
                    self._leases(reply), Notice("lease", django_messages.ERROR, unreachable=unreachable, reply=text)
                )

    @with_kea_client_config(lease_query_max_unpaged_leases=100)
    def test_a_refused_lease_query_and_a_value_error_stay_outside_the_rule(self):
        with stub_kea({"stat-lease4-get": {"result": 2, "text": "unknown command"}}):
            client = self.server.get_client(version=4)
            with self.assertRaises(LeaseQueryPreflightUnavailable):
                load_snapshot(
                    self.server,
                    "lease",
                    lambda: client.lease_search(parse_lease_query(4, "subnet_id", "12"), server_id=self.server.pk),
                )
            with self.assertRaises(ValueError):
                load_snapshot(self.server, "lease", lambda: client.lease_get_page(4, limit=0, server_id=1))


class TestOneServerReadsSeveralSnapshots(_ViewTestBase):
    """Each distinct line shows once, at the level of the worst Snapshot of the Server that reported it."""

    def test_a_shared_line_takes_the_worst_level(self):
        shared = "Kea configuration facts are unavailable."
        identity_only = {**_UNAVAILABLE, "subnet4-list": _subnet_list(4, [_SUBNET])}
        with stub_kea(identity_only):
            catalogue = notice(subnet_catalogue.display(self.server, 4))
            configuration = notice(server_configuration.for_verification(self.server, 4))
        # The Catalogue keeps its verified Subnets, so it reports the failed configuration read as a warning.
        self.assertEqual(catalogue.level, django_messages.WARNING)
        self.assertIn(shared, catalogue.lines)
        request = self._make_request()
        show_notices(request, catalogue, None, configuration)
        shown = [(message.level, message.message) for message in get_messages(request)]
        self.assertEqual([text for _level, text in shown].count(shared), 1)
        self.assertIn((django_messages.ERROR, shared), shown)
        self.assertEqual(shown[-1], (django_messages.ERROR, HEADLINES["configuration"]))

    @override_settings(MESSAGE_STORAGE="django.contrib.messages.storage.session.SessionStorage")
    def test_a_shared_line_takes_the_worst_level_in_session_storage(self):
        self.test_a_shared_line_takes_the_worst_level()

    def test_two_servers_that_report_one_line_keep_it_each(self):
        with stub_kea(_INCOMPLETE):
            incomplete = notice(server_configuration.for_verification(self.server, 4))
        other = type(self.server).objects.create(name="other-kea", ca_url="https://other.example.com")
        lists = ServerNotices()
        lists.add(self.server, incomplete)
        lists.add(other, incomplete)
        self.assertEqual(lists.warnings, [(self.server.name, _INVALID_POOLS), (other.name, _INVALID_POOLS)])
        self.assertEqual(lists.errors, [])


class TestSubnetEditNotices(_ViewTestBase):
    """The Subnet edit page reads its form hints from the display configuration, and needs its Shared Network list."""

    def test_an_unavailable_display_configuration_is_an_error_next_to_the_refusal(self):
        subnet = {"id": 42, "subnet": "10.0.0.0/24", "pools": [], "option-data": []}
        with stub_kea(
            {
                "subnet4-list": _subnet_list(4, [{**subnet, "shared-network-name": None}]),
                "subnet4-get": {"result": 0, "arguments": {"subnet4": [subnet]}},
                # The prepare read gets the configuration; the display read of the hints fails.
                "config-get": queued(_config4(subnet), requests.ConnectionError("configuration unavailable")),
            }
        ):
            response = self.client.get(
                reverse(
                    "plugins:netbox_kea:server_subnet_edit", kwargs={"pk": self.server.pk, "family": 4, "subnet_id": 42}
                )
            )
        self.assertEqual(response.status_code, 302)
        self.assertIn((django_messages.ERROR, NETWORKS_NOT_LOADED), _page_messages(response))
        self.assertIn((django_messages.ERROR, HEADLINES["configuration"]), _page_messages(response))


class TestStatusPageNotices(_ViewTestBase):
    """The status page reads the Server Configuration of both families of one Server."""

    def test_one_failure_of_both_families_shows_once(self):
        failure = requests.ConnectionError("unreachable")
        with stub_kea({"status-get": failure, "version-get": failure, "config-get": failure}):
            response = self.client.get(
                reverse("plugins:netbox_kea:server_status_data", args=[self.server.pk]), HTTP_HX_REQUEST="true"
            )
        self.assertContains(response, HEADLINES["configuration"], count=1)
        self.assertContains(response, "Kea configuration facts are unavailable.", count=1)
        self.assertContains(response, "alert-danger")
        self.assertEqual(_page_messages(response), [])


class TestLeaseSearchFormNotice(_ViewTestBase):
    """The lease search form shows the Catalogue Notice inline, also in the htmx partial."""

    def test_an_unavailable_catalogue_is_an_inline_error(self):
        url = reverse("plugins:netbox_kea:server_leases", kwargs={"pk": self.server.pk, "family": 4})
        with stub_kea({**_UNAVAILABLE, "lease4-get-page": lease_page()}):
            page = self.client.get(url)
            partial = self.client.get(url, {"q": "", "by": ""}, HTTP_HX_REQUEST="true")
        for response in (page, partial):
            with self.subTest(htmx=response is partial):
                self.assertEqual(response.status_code, 200)
                # One alert holds the headline, then each diagnostic as a list item.
                self.assertContains(response, 'class="alert alert-danger py-2 px-3 mb-3 small"', count=1)
                self.assertContains(response, f"<strong>{HEADLINES['catalogue']}</strong>", html=True)
                self.assertContains(response, f"<li>{_IDENTITY_UNAVAILABLE}</li>", html=True)

    def test_an_incomplete_catalogue_is_an_inline_warning_without_a_headline(self):
        display_cache.rotate_configuration(self.server, 4)
        with stub_kea(_INCOMPLETE):
            response = self.client.get(
                reverse("plugins:netbox_kea:server_leases", kwargs={"pk": self.server.pk, "family": 4})
            )
        self.assertContains(response, 'class="alert alert-warning py-2 px-3 mb-3 small"', count=1)
        self.assertContains(response, f"<li>{_INVALID_POOLS}</li>", html=True)
        self.assertNotContains(response, HEADLINES["catalogue"])


class TestRecordPagesShowAFailedReadThroughTheLoader(_ViewTestBase):
    """A failed Reservation or Lease read shows the unavailable Notice in the channel of its page."""

    def test_the_reservation_page_shows_the_headline_once_in_its_record_list(self):
        responses = {**_catalogue_responses(4, 20, "198.18.0.0/24"), "reservation-get-page": ["not", "entries"]}
        with stub_kea(responses):
            response = self.client.get(
                reverse("plugins:netbox_kea:server_reservations", kwargs={"pk": self.server.pk, "family": 4})
            )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(_page_messages(response), [])
        self.assertEqual(_danger_alerts(response), [(HEADLINES["reservation"], [])])
        # A failed read is not an incomplete Snapshot, so the page gives it no second headline.
        self.assertNotContains(response, "Snapshot is incomplete")
        self.assertNotContains(response, "This bounded Snapshot is complete")

    def test_the_lease_search_partial_shows_the_headline_inline(self):
        with stub_kea({**_COMPLETE, "lease4-get-by-hw-address": requests.ConnectionError("unreachable")}):
            response = self.client.get(
                reverse("plugins:netbox_kea:server_leases", kwargs={"pk": self.server.pk, "family": 4}),
                {"by": "hw", "q": "aa:bb:cc:dd:ee:ff"},
                HTTP_HX_REQUEST="true",
            )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(_danger_alerts(response), [("Failed to load Leases from Kea.", [])])
        self.assertNotContains(response, 'id="lease-delete-form"')

    def test_the_reservation_page_shows_keas_answer_under_the_headline(self):
        refusal = {"result": 1, "text": "the host backend is down"}
        responses = {**_catalogue_responses(4, 20, "198.18.0.0/24"), "reservation-get-page": refusal}
        with stub_kea(responses):
            response = self.client.get(
                reverse("plugins:netbox_kea:server_reservations", kwargs={"pk": self.server.pk, "family": 4})
            )
        self.assertEqual(
            _danger_alerts(response), [(HEADLINES["reservation"], ["Kea replied: the host backend is down"])]
        )

    def test_a_missing_host_cmds_hook_shows_its_panel_and_no_second_guidance(self):
        unsupported = {"result": 2, "text": "unknown command 'reservation-get-page'"}
        responses = {**_catalogue_responses(4, 20, "198.18.0.0/24"), "reservation-get-page": unsupported}
        # The configuration loads no hook, so the mutation capabilities name the missing host_cmds hook too.
        responses["config-get"]["arguments"]["Dhcp4"]["hooks-libraries"] = []
        with stub_kea(responses):
            response = self.client.get(
                reverse("plugins:netbox_kea:server_reservations", kwargs={"pk": self.server.pk, "family": 4})
            )
        self.assertContains(response, "hook library is not loaded on this Kea server", count=1)
        self.assertContains(response, "host_cmds", count=1)
        self.assertNotContains(response, "The required hook library may not be loaded")
        self.assertEqual(_danger_alerts(response), [])

    @with_kea_client_config(lease_query_max_unpaged_leases=100)
    def test_a_refused_lease_query_keeps_its_own_message(self):
        with stub_kea({**_COMPLETE, "stat-lease4-get": {"result": 2, "text": "unknown command"}}):
            response = self.client.get(
                reverse("plugins:netbox_kea:server_leases", kwargs={"pk": self.server.pk, "family": 4}),
                {"by": "subnet_id", "q": "1"},
                HTTP_HX_REQUEST="true",
            )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Load the stat_cmds hook or disable the guard explicitly.")
        self.assertNotContains(response, HEADLINES["lease"])


class TestCombinedPagesKeepANoticePerServer(_ViewTestBase):
    """A combined page fills its per-Server lists from the Notices and never merges two Servers."""

    def test_two_servers_that_report_one_diagnostic_show_it_under_each(self):
        other = type(self.server).objects.create(name="other-kea", ca_url="https://other.example.com", dhcp4=True)
        with stub_kea({**_INCOMPLETE, "stat-lease4-get": {"result": 2, "text": "unknown command"}}):
            response = self.client.get(reverse("plugins:netbox_kea:combined_subnets", kwargs={"family": 4}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["errors"], [])
        self.assertCountEqual(
            response.context["warnings"], [(self.server.name, _INVALID_POOLS), (other.name, _INVALID_POOLS)]
        )
        self.assertContains(response, _INVALID_POOLS, count=2)

    def test_a_failed_reservation_read_is_an_error_of_its_server(self):
        refusal = {"result": 1, "text": "the host backend is down"}
        responses = {**_catalogue_responses(4, 20, "198.18.0.0/24"), "reservation-get-page": refusal}
        with stub_kea(responses):
            response = self.client.get(reverse("plugins:netbox_kea:combined_reservations", kwargs={"family": 4}))
        self.assertEqual(response.status_code, 200)
        reply = "Kea replied: the host backend is down"
        self.assertEqual(
            response.context["errors"], [(self.server.name, HEADLINES["reservation"]), (self.server.name, reply)]
        )
        self.assertContains(response, '<div class="alert alert-danger mt-3" role="alert">')
        self.assertContains(response, f"<li><strong>{self.server.name}</strong>: {HEADLINES['reservation']}</li>")
        self.assertContains(response, f"<li><strong>{self.server.name}</strong>: {reply}</li>")

    def test_a_client_that_cannot_be_built_is_an_error_with_the_headline_of_its_kind(self):
        type(self.server).objects.filter(pk=self.server.pk).update(
            client_key_path="/tls/client.key", client_cert_path=""
        )
        with stub_kea({}) as kea:
            reservations = self.client.get(reverse("plugins:netbox_kea:combined_reservations", kwargs={"family": 4}))
        self.assertEqual(kea.commands(), [])
        settings = "The Kea client settings of Server test-kea are invalid. Check the client certificate and key."
        self.assertEqual(
            reservations.context["errors"],
            [(self.server.name, HEADLINES["reservation"]), (self.server.name, settings)],
        )


class TestReservationEditNotice(_ViewTestBase):
    """The Reservation edit page reads the displayed Catalogue for its hostname suffix, so it shows its Notice."""

    def _edit(self, responses: dict):
        url = reverse(
            "plugins:netbox_kea:server_reservation_edit", kwargs={"pk": self.server.pk, "family": 4, "subnet_id": 20}
        )
        current = {"subnet-id": 20, "hw-address": "aa:bb:cc:dd:ee:ff"}
        with stub_kea({**responses, "reservation-get": _res_get(current)}):
            return self.client.get(url, {"identifier_type": "hw-address", "identifier": "aa:bb:cc:dd:ee:ff"})

    def test_an_incomplete_catalogue_is_a_warning_on_the_form(self):
        identity_only = {
            **_catalogue_responses(4, 20, "198.18.0.0/24"),
            "config-get": requests.ConnectionError("configuration unavailable"),
        }
        response = self._edit(identity_only)
        self.assertEqual(response.status_code, 200)
        self.assertIn((django_messages.WARNING, "Kea configuration facts are unavailable."), _page_messages(response))

    def test_an_unavailable_catalogue_stops_the_target_read_with_one_catalogue_notice(self):
        failure = requests.ConnectionError("unreachable")
        response = self._edit({"subnet4-list": failure, "config-get": failure})
        self.assertEqual(response.status_code, 302)
        messages = _page_messages(response)
        self.assertEqual(messages[0], (django_messages.ERROR, HEADLINES["catalogue"]))
        self.assertEqual([text for _level, text in messages].count(_IDENTITY_UNAVAILABLE), 1)
        self.assertNotIn(HEADLINES["reservation_target"], [text for _level, text in messages])


_CONFIGURATION_UNAVAILABLE = "Kea configuration facts are unavailable."
_IDENTITY_ONLY = {"subnet4-list": _subnet_list(4, [_SUBNET]), "config-get": requests.ConnectionError("unavailable")}


class TestNoticeGapsFromReview(_ViewTestBase):
    """Pages that read a Snapshot show its Notice once, in a channel that renders it."""

    # The Server tab lists, the Snapshot kind of each, and the detail of its unavailable Notice.
    _LISTS = (
        ("server_subnets", "catalogue", _IDENTITY_UNAVAILABLE),
        ("server_shared_networks", "configuration", _CONFIGURATION_UNAVAILABLE),
    )

    def test_a_list_table_refresh_shows_the_notice_out_of_band_and_queues_no_message(self):
        # NetBox renders htmx/table.html without messages, so a queued one would surface on the next page.
        for route, kind, detail in self._LISTS:
            with self.subTest(route=route):
                url = reverse(f"plugins:netbox_kea:{route}", kwargs={"pk": self.server.pk, "family": 4})
                display_cache.rotate_configuration(self.server, 4)
                with stub_kea(_UNAVAILABLE):
                    failed = self.client.get(url, HTTP_HX_REQUEST="true")
                self.assertEqual(failed.status_code, 200)
                self.assertTemplateNotUsed(failed, "generic/object_children.html")
                self.assertEqual(_page_messages(failed), [])
                self.assertContains(failed, '<div id="list-notice" hx-swap-oob="true">')
                self.assertContains(failed, f"<strong>{HEADLINES[kind]}</strong>", html=True)
                self.assertContains(failed, f"<li>{detail}</li>", html=True)
                # A later refresh with a complete read clears the slot.
                display_cache.rotate_configuration(self.server, 4)
                with stub_kea({**_COMPLETE, "stat-lease4-get": {"result": 2, "text": "unknown command"}}):
                    recovered = self.client.get(url, HTTP_HX_REQUEST="true")
                self.assertContains(recovered, '<div id="list-notice" hx-swap-oob="true"></div>', html=True)

    def test_a_list_page_has_an_empty_notice_slot_and_shows_the_notice_as_messages(self):
        for route, kind, _detail in self._LISTS:
            with self.subTest(route=route):
                display_cache.rotate_configuration(self.server, 4)
                with stub_kea(_UNAVAILABLE):
                    response = self.client.get(
                        reverse(f"plugins:netbox_kea:{route}", kwargs={"pk": self.server.pk, "family": 4})
                    )
                self.assertContains(response, '<div id="list-notice"></div>', html=True)
                self.assertIn((django_messages.ERROR, HEADLINES[kind]), _page_messages(response))

    def test_the_pool_add_form_shown_again_warns_about_an_incomplete_catalogue(self):
        """The overlap check reads the displayed Pools, so the form shown again names the Catalogue it read."""
        url = reverse(
            "plugins:netbox_kea:server_subnet_pool_add", kwargs={"pk": self.server.pk, "family": 4, "subnet_id": 1}
        )
        display_cache.rotate_configuration(self.server, 4)
        with stub_kea(_IDENTITY_ONLY):
            response = self.client.post(url, {"subnet_cidr": "198.18.0.0/24", "pool": "nonsense"})
        self.assertEqual(response.status_code, 200)
        self.assertIn((django_messages.WARNING, _CONFIGURATION_UNAVAILABLE), _page_messages(response))

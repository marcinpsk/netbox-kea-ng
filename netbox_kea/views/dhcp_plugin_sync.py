# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""Views for the optional "Sync to DHCP plugin" integration: the import, its latest run, and the drift card.

These are inert unless ``dhcp_plugin.runs_for`` allows the integration for the server:
the per-server tab hides itself, the page and the drift card read no Kea and show why, and the sync action
refuses. The drift card reads Kea as the import does, and changes nothing.
"""

from __future__ import annotations

import logging
from collections import defaultdict
from dataclasses import dataclass, field, replace
from enum import StrEnum
from typing import Any

from django.contrib import messages
from django.db.models import Count
from django.http import HttpRequest, HttpResponseForbidden, HttpResponseRedirect
from django.urls import reverse
from django.views import View
from netbox.views import generic
from utilities.views import register_model_view

from ..constants import Family
from ..dhcp_mapping_lifecycle import ImportEventsNotDispatched, MetadataBusy
from ..integrations import dhcp_plugin
from ..integrations.dhcp_import import (
    FamilyRead,
    UnsupportedPluginVersion,
    enabled_versions,
    read_family,
    run_dhcp_plugin_import,
)
from ..integrations.dhcp_import_mappings import mapped_rows
from ..integrations.dhcp_import_plan import MappingSource, mapped_kinds, observations, plan_family
from ..integrations.dhcp_import_report import KIND_LABELS, OUTCOME_LABELS, Kind, Outcome
from ..integrations.dhcp_import_stale import stale_judgment
from ..models import DhcpImportTrigger, Server
from ..sync_permissions import sync_gate
from ..tables import DhcpImportEntryTable
from .notices import Notice
from .server_scope import CHANGE_REFUSED, ServerAccess, ServerAccessMixin
from .workspace import server_family_url

logger = logging.getLogger(__name__)


def sync_nav_context(
    request: HttpRequest, server: Server, subsection: str, *, integration_runs: bool
) -> dict[str, Any]:
    """Return the Sync subsections, IPAM and DHCP Plugin, or none when the integration does not run for *server*."""
    if not integration_runs:
        return {"sync_subsections": []}
    return {
        "sync_subsections": [
            (key, label, server_family_url(request, server, name), key == subsection)
            for key, label, name in (
                ("ipam", "IPAM", "server_sync_status"),
                ("dhcp_plugin", "DHCP Plugin", "server_dhcp_plugin"),
            )
        ]
    }


def _summary_problems(summary) -> list[str]:
    """Return one note per non-zero problem count in *summary*.

    Every note is reported together: an if/elif chain hid the later counts whenever
    an earlier one was set, so one import could look cleaner than it was.
    """
    problems = []
    if summary.reservations_unread:
        problems.append(
            "The Reservation Snapshot could not be read in full. "
            "Check Snapshot diagnostics and logs for read or validation errors. Reservation counts may be incomplete."
        )
    if summary.reservations_quarantined:
        problems.append(f"{summary.reservations_quarantined} malformed reservation(s) were quarantined.")
    if summary.reservations_skipped:
        problems.append(f"{summary.reservations_skipped} reservation(s) were skipped after they were read.")
    if summary.foreign_addresses_skipped:
        problems.append(
            f"{summary.foreign_addresses_skipped} manually curated NetBox IP(s) were left unchanged. "
            "Use the per-reservation Sync to claim one."
        )
    if summary.owner_disagreements:
        problems.append(f"{summary.owner_disagreements} IPAM owner disagreement(s) left the shared objects unchanged.")
    if summary.addresses_unattached:
        problems.append(
            f"{summary.addresses_unattached} reserved address(es) were not attached because no NetBox IP "
            "holds them. A Global Reservation has no Subnet to size an address from."
        )
    if summary.errors:
        problems.append(f"{summary.errors} errors occurred. See the logs.")
    return problems


def _summary_text(version: int, summary) -> str:
    """Return the counts of one family's import, with a note for each other non-zero count."""
    text = (
        f"DHCPv{version}: {summary.subnets_created} subnets created, "
        f"{summary.subnets_updated} updated, {summary.pools_created} pools, "
        f"{summary.reservations_created} reservations created, "
        f"{summary.reservations_updated} updated, "
        f"{summary.options_created} options created, {summary.options_updated} updated, "
        f"{summary.client_classes_created} client classes created, "
        f"{summary.client_classes_updated} updated, "
        f"{summary.shared_networks_created} shared networks created, "
        f"{summary.shared_networks_updated} updated, "
        f"{summary.removed} stale objects removed"
    )
    notes = []
    if summary.option_defs_created:
        notes.append(f"{summary.option_defs_created} custom option definition(s) created")
    if summary.pd_pools_created:
        notes.append(f"{summary.pd_pools_created} delegated-prefix Pool(s) created")
    if summary.options_skipped:
        notes.append(f"{summary.options_skipped} option(s) skipped (unresolved/invalid)")
    if summary.shared_networks_unsupported:
        notes.append(f"{summary.shared_networks_unsupported} Shared Network(s) unsupported; see Latest run")
    return f"{text} ({'; '.join(notes)})" if notes else text


_SHOWN_OBJECTS = 50


class DriftState(StrEnum):
    """How one object of the drift card stands between live Kea and its DHCP Import Mapping."""

    # Kea has the object, and no mapping names it.
    MISSING = "missing"
    # The observation no longer reports the mapped row, no gap covers it, and no row that stays uses it now.
    STALE = "stale"
    # A stale row that a row that stays uses now. The run updates the other rows first; it removes it when no use stays.
    KEPT = "kept"
    # The observation did not report the mapped row, and a gap of it covers the row, so it cannot judge it.
    UNSEEN = "unseen"
    # Kea was not read for the family.
    UNKNOWN = "unknown"


# The badge text and colour of each state.
_STATE_BADGES: dict[DriftState, tuple[str, str]] = {
    DriftState.MISSING: ("Missing", "info"),
    DriftState.STALE: ("Stale", "warning"),
    DriftState.KEPT: ("Kept", "primary"),
    DriftState.UNSEEN: ("Not seen", "secondary"),
    DriftState.UNKNOWN: ("Unknown", "secondary"),
}


@dataclass(frozen=True)
class DriftObject:
    """One object that live Kea and the DHCP Import Mappings disagree on, or that the read cannot judge."""

    kind: Kind
    path: str
    state: DriftState
    # The mapped DHCP plugin row; a missing object has none. The plugin is optional, so its models have no type here.
    target: Any = None
    # The name of the imported row, from its own fields and the related rows that the user may view.
    name: str = ""
    # The object that the imported DHCP Option is assigned to, when the user may view it.
    assigned: Any = None
    # The use that keeps a stale row now, as the removal words it: in counts only.
    reason: str = ""

    @property
    def label(self) -> str:
        """Return the label of the kind."""
        return KIND_LABELS[self.kind]

    @property
    def badge(self) -> tuple[str, str]:
        """Return the badge text and colour of the state."""
        return _STATE_BADGES[self.state]


@dataclass(frozen=True)
class KindDrift:
    """The counts of one mapped kind of one family, and why its observation is Incomplete ("" when Complete)."""

    kind: Kind
    in_step: int
    missing: int
    stale: int
    kept: int
    unseen: int
    incomplete: str

    @property
    def label(self) -> str:
        """Return the label of the kind."""
        return KIND_LABELS[self.kind]


@dataclass
class FamilyDrift:
    """The drift of one family: per-kind counts and the objects to show, or why Kea could not be read."""

    family: int
    kinds: list[KindDrift] = field(default_factory=list)
    objects: list[DriftObject] = field(default_factory=list)
    hidden: int = 0
    notice: Notice | None = None
    unparsable: bool = False

    def show(self, objects: list[DriftObject]) -> None:
        """Add *objects* until the family shows the shown number, and count the others as hidden."""
        room = max(_SHOWN_OBJECTS - len(self.objects), 0)
        self.objects.extend(objects[:room])
        self.hidden += max(len(objects) - room, 0)


def family_drift(server: Server, family: Family, user) -> FamilyDrift:
    """Compare a live read of *family* with its DHCP Import Mappings, through the judgment that the removal uses.

    A missing object is in Kea without a mapping. A stale object has a mapping that the observation no longer reports
    and that no gap of the observation covers. When no row that stays uses it now, the next run tries to remove it. When
    a row that stays uses it now, it is kept, with the reason of the removal. The card shows the rows as they are now:
    the run updates the other rows first, so it removes a kept row when these updates remove its last use. An unobserved
    row that a gap covers is not seen, and a mapping confirmed after the read began is in step. A family that Kea did
    not give leaves every mapped row unknown. An object names its imported row only when *user* may view it.
    """
    drift = FamilyDrift(family)
    read = read_family(server, family)
    if not isinstance(read, FamilyRead):
        drift.notice, drift.unparsable = read, read is None
        for kind, rows in mapped_rows(server, family).items():
            drift.show(_drift_objects(family, kind, rows, DriftState.UNKNOWN))
        drift.objects = _viewable_targets(drift.objects, user)
        return drift
    plan = plan_family(read.config, read.reservations)
    observed = observations(plan)
    judgment = stale_judgment(server, plan, observed)
    for kind in mapped_kinds(family):
        observation, judged = observed[kind], judgment.kinds[kind]
        missing = dict.fromkeys(observation.sources - judged.observed.keys())
        kept = {source: row.target for source, row in judged.kept.items()}
        reasons = {source: row.reason for source, row in judged.kept.items()}
        drift.kinds.append(
            KindDrift(
                kind,
                in_step=len(judged.observed) + len(judged.newer),
                missing=len(missing),
                stale=len(judged.removable),
                kept=len(kept),
                unseen=len(judged.not_judged),
                incomplete=observation.incomplete,
            )
        )
        drift.show(_drift_objects(family, kind, missing, DriftState.MISSING))
        drift.show(_drift_objects(family, kind, judged.removable, DriftState.STALE))
        drift.show(_drift_objects(family, kind, kept, DriftState.KEPT, reasons))
        drift.show(_drift_objects(family, kind, judged.not_judged, DriftState.UNSEEN))
    drift.objects = _viewable_targets(drift.objects, user)
    return drift


def _viewable_targets(objects: list[DriftObject], user) -> list[DriftObject]:
    """Keep the imported row of each object only when *user* may view it, and name it from what *user* may view.

    An Option and an Option Definition take their name from their own fields and the related rows that *user* may
    view: the definition of the Option, the DHCP Server or client class of the definition. An Option also names the
    object that it is assigned to, when *user* may view it. Each related model takes one restricted query, so the card
    reads a fixed number of queries for any number of rows.
    """
    pks: dict[Any, set[int]] = defaultdict(set)
    for obj in objects:
        if obj.target is not None:
            pks[obj.target._meta.concrete_model].add(obj.target.pk)
    viewable = {}
    for model, selected in pks.items():
        for row in model.objects.restrict(user, "view").filter(pk__in=selected):
            viewable[model, row.pk] = row
    rows = list(viewable.values())
    options = [row for row in rows if row._meta.model_name == "option"]
    names = _names(rows, options, user)
    assigned = _viewable_assigned(options, user)
    return [_shown(obj, viewable, names, assigned) for obj in objects]


def _shown(obj: DriftObject, viewable: dict, names: dict, assigned: dict[int, Any]) -> DriftObject:
    """Return *obj* with its viewable row and its name, and for an Option the viewable object that it is assigned to."""
    if obj.target is None:
        return obj
    row = viewable.get((obj.target._meta.concrete_model, obj.target.pk))
    if row is None:
        return replace(obj, target=None)
    parent = assigned.get(row.pk) if obj.kind == Kind.OPTION else None
    return replace(obj, target=row, name=names[row._meta.model_name, row.pk], assigned=parent)


def _restricted(model, pks: set[int], user) -> dict[int, Any]:
    """Return the rows of *model* among *pks* that *user* may view, by pk: one query, none for no pk."""
    return {row.pk: row for row in model.objects.restrict(user, "view").filter(pk__in=pks)} if pks else {}


def _names(rows: list, options: list, user) -> dict[tuple[str, int], str]:
    """Return the name of each viewable row, by model name and pk, with no related name that *user* may not view."""
    definitions = [row for row in rows if row._meta.model_name == "optiondefinition"]
    if options:
        model = options[0]._meta.get_field("definition").related_model
        of_options = _restricted(model, {option.definition_id for option in options}, user)
        definitions.extend(of_options.values())
    owners = {}
    if definitions:
        meta = definitions[0]._meta
        for relation in ("dhcp_server", "client_class"):
            pks = {getattr(definition, f"{relation}_id") for definition in definitions} - {None}
            owners[relation] = _restricted(meta.get_field(relation).related_model, pks, user)

    def definition_name(definition) -> str:
        name = f"{definition.space} {definition.name} ({definition.code})"
        for relation, viewable in owners.items():
            owner = viewable.get(getattr(definition, f"{relation}_id"))
            if owner is not None:
                return f"{name} [{owner.name}]"
        return name

    by_pk = {definition.pk: definition_name(definition) for definition in definitions}
    names = {
        (row._meta.model_name, row.pk): str(row)
        for row in rows
        if row._meta.model_name not in ("option", "optiondefinition")
    }
    names.update({("optiondefinition", pk): name for pk, name in by_pk.items()})
    # An Option whose definition the user may not view is named by its kind.
    names.update(
        {("option", option.pk): by_pk.get(option.definition_id, KIND_LABELS[Kind.OPTION]) for option in options}
    )
    return names


def _viewable_assigned(options: list, user) -> dict[int, Any]:
    """Return the object that each Option is assigned to, by Option pk, when *user* may view it. One query per model."""
    from django.contrib.contenttypes.models import ContentType

    pks: dict[int, set[int]] = defaultdict(set)
    for option in options:
        pks[option.assigned_object_type_id].add(option.assigned_object_id)
    found = {}
    for type_id, selected in pks.items():
        model = ContentType.objects.get_for_id(type_id).model_class()
        found.update({(type_id, pk): row for pk, row in _restricted(model, selected, user).items()})
    return {option.pk: found.get((option.assigned_object_type_id, option.assigned_object_id)) for option in options}


def _drift_objects(
    family: int,
    kind: Kind,
    rows: dict[MappingSource, Any],
    state: DriftState,
    reasons: dict[MappingSource, str] | None = None,
) -> list[DriftObject]:
    """Return one object of *state* for each source of *rows*, with its reason from *reasons*, in Kea path order."""
    objects = [
        DriftObject(kind, source.path(family), state, row, reason=(reasons or {}).get(source, ""))
        for source, row in rows.items()
    ]
    return sorted(objects, key=lambda obj: obj.path)


@register_model_view(Server, "dhcp_plugin")
class ServerDhcpPluginView(ServerAccessMixin, generic.ObjectView):
    """Sync subsection: the import, its latest run, and the drift card that htmx loads after the page."""

    server_action = "view"
    family_scoped = False
    workspace_section = "sync"
    queryset = Server.objects.all()
    template_name = "netbox_kea/server_dhcp_plugin.html"

    def get_extra_context(self, request, instance):
        """Return the import and latest-run context. The page reads no Kea: htmx loads the drift card after it."""
        refusal = dhcp_plugin.integration_refusal(instance)
        return {
            "integration_refusal": refusal,
            "mapping_unavailable": _mapping_unavailable() if not refusal else None,
            "sync_refusal": _sync_refusal(self.access),
            **latest_run_context(request, instance),
            **sync_nav_context(request, instance, "dhcp_plugin", integration_runs=not refusal),
        }


def _mapping_unavailable() -> str | None:
    """Return why the active branch cannot read DHCP Import Mappings, or ``None`` when it can."""
    from ..dhcp_mapping_lifecycle import MappingUnavailable, require_branch_mappings

    try:
        require_branch_mappings()
    except MappingUnavailable as error:
        return str(error)
    return None


@register_model_view(Server, "dhcp_plugin_drift")
class ServerDhcpPluginDriftView(ServerAccessMixin, generic.ObjectView):
    """The drift card of the DHCP Plugin page: a live read of every enabled family against its mappings.

    htmx loads it after the page. Every refusal and every failed read is a 200 reply with a warning, because htmx
    swaps no error reply.
    """

    server_action = "view"
    family_scoped = False
    queryset = Server.objects.all()
    template_name = "netbox_kea/inc/dhcp_plugin_drift.html"

    def get_extra_context(self, request, instance):
        """Return the drift of each enabled family, or why the card cannot read it."""
        refusal = dhcp_plugin.integration_refusal(instance) or _mapping_unavailable()
        if refusal:
            return {"drift_refusal": refusal}
        return {"families": [family_drift(instance, family, request.user) for family in enabled_versions(instance)]}


def latest_run_context(request: HttpRequest, server: Server) -> dict[str, Any]:
    """Return the latest stored DHCP Import run of *server*, its counts per family and kind, and its entry table."""
    run = server.dhcp_import_runs.first()
    if run is None:
        return {"latest_run": None}
    counts: dict[tuple[int, str], dict[str, int]] = {}
    for row in run.entries.values("family", "kind", "outcome").annotate(total=Count("pk")):
        counts.setdefault((row["family"], row["kind"]), {})[row["outcome"]] = row["total"]
    count_rows = [
        {
            "family": family,
            "kind": KIND_LABELS[Kind(kind)],
            "counts": [by_outcome.get(outcome, 0) for outcome in Outcome],
        }
        for (family, kind), by_outcome in sorted(counts.items(), key=lambda item: (item[0][0], _KIND_ORDER[item[0][1]]))
    ]
    table = DhcpImportEntryTable(run.entries.all(), user=request.user)
    table.configure(request)
    return {
        "latest_run": run,
        "run_outcomes": list(OUTCOME_LABELS.values()),
        "run_count_rows": count_rows,
        "run_entry_table": table,
    }


_KIND_ORDER = {kind.value: index for index, kind in enumerate(KIND_LABELS)}


def _sync_refusal(access: ServerAccess) -> str:
    """Return why the user may not run the import on the Server, or an empty string when the user may.

    The import needs change permission on the Server and the manual Sync rule for its IPAM, DCIM and DHCP plugin writes.
    """
    if not access.can_change:
        return CHANGE_REFUSED
    return sync_gate(access.user, dhcp_plugin.import_permissions(access.server)).reason


class ServerDhcpPluginSyncNowView(ServerAccessMixin, View):
    """POST-only: import this server's live Kea data-tier config into the DHCP plugin."""

    server_action = "view"
    family_scoped = False

    def post(self, request, pk):
        """Run the import and report a per-version summary."""
        server = self.server
        redirect = HttpResponseRedirect(reverse("plugins:netbox_kea:server_dhcp_plugin", args=[pk]))

        if refusal := dhcp_plugin.integration_refusal(server):
            messages.error(request, refusal)
            return redirect
        if refusal := _sync_refusal(self.access):
            return HttpResponseForbidden(refusal)

        try:
            results = run_dhcp_plugin_import(server, DhcpImportTrigger.MANUAL)
        except (MetadataBusy, UnsupportedPluginVersion) as error:
            messages.error(request, error.message)
            return redirect
        except ImportEventsNotDispatched:
            logger.exception("The events of the DHCP-plugin import for server %s could not be dispatched", server.name)
            messages.error(
                request,
                "The DHCP-plugin import saved its changes, but an event dispatch failed, and some events "
                "may already have been sent. The import stopped. See the server logs.",
            )
            return redirect
        except Exception:
            # The import writes NetBox and DHCP plugin rows; a failure of any of them ends the import.
            logger.exception("DHCP-plugin import failed for server %s", server.name)
            messages.error(request, "An internal error occurred during the DHCP-plugin import.")
            return redirect

        if not results:
            messages.warning(request, "No Kea configuration could be imported. See server logs.")
            return redirect

        for version, summary in results:
            if isinstance(summary, Notice):
                for line in summary.lines:
                    messages.add_message(request, summary.level, f"DHCPv{version}: {line}")
                continue
            text = _summary_text(version, summary)
            problems = _summary_problems(summary)
            if problems:
                messages.warning(request, f"{text}. {' '.join(problems)}")
            else:
                messages.success(request, text + ".")
        return redirect

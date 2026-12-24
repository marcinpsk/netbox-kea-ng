# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""The one owner of every netbox-branching fact the plugin relies on (ADRs 0007 and 0017).

netbox-branching is optional. Without it, every function here is a no-op. This is the only
module in the plugin that imports ``netbox_branching``, and it uses only its documented plugin API.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from http import HTTPStatus
from typing import TYPE_CHECKING, Any

from django.apps import apps
from django.conf import settings
from django.contrib import messages
from django.core.exceptions import ImproperlyConfigured, ObjectDoesNotExist
from django.db import connections, models
from django.db.models.signals import pre_delete, pre_save
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.middleware.gzip import GZipMiddleware
from django.shortcuts import render
from django.urls import reverse
from django.utils.html import escape
from django.utils.module_loading import import_string
from django_htmx.http import HttpResponseClientRedirect, HttpResponseClientRefresh
from packaging.version import Version
from rest_framework.permissions import SAFE_METHODS
from utilities.exceptions import AbortRequest

if TYPE_CHECKING:
    from netbox.plugins import PluginConfig

APP_LABEL = "netbox_kea"
BRANCHING_APP_LABEL = "netbox_branching"
# 1.2.2 refuses an API request that names an unready branch before any view runs.
REQUIRED_BRANCHING_VERSION = "1.2.2"
SOURCES_HEADER = "X-NetBox-Kea-Sources"
# The REST "code" of each refusal.
BRANCH_WRITE_REFUSED = "branch_write_refused"
BRANCH_SELECTION_UNUSABLE = "branch_selection_unusable"
# The model whose delete in a branch means a delete of an object that a Kea Server owns (ADR 0006).
OWNERSHIP_LINK_LABEL = f"{APP_LABEL}.IPAMOwnershipLink"


class BranchActive(AbortRequest):
    """A plugin change was refused because a branch is active. Not a KeaException, so no Kea handler catches it.

    An AbortRequest, so a NetBox view rolls back, clears its queued events and shows ``message``. NetBox marks
    ``message`` safe, so it holds the escaped text.
    """

    def __init__(self, operation: str, branch: Any) -> None:
        self.text = f"{operation} is refused. {_branch_refused_text(branch)}"
        super().__init__(escape(self.text))
        self.operation = operation
        self.branch = branch

    def __str__(self) -> str:
        return self.text


def installed() -> bool:
    """Return whether netbox-branching is an installed app."""
    return apps.is_installed(BRANCHING_APP_LABEL)


def active_branch() -> Any:
    """Return the active Branch, or None when no branch is active or netbox-branching is absent."""
    if not installed():
        return None
    from netbox_branching.contextvars import active_branch as branch_context

    return branch_context.get()


def connection_aliases() -> set[str]:
    """Return the configured database aliases and the connection alias of the active branch, if any.

    An open connection of a branch that is not active is not in the set (ADR 0017).
    """
    aliases = set(connections)
    if (branch := active_branch()) is not None:
        aliases.add(branch.connection_name)
    return aliases


def refuse_in_branch(operation: str) -> None:
    """Raise BranchActive when a branch is active."""
    if (branch := active_branch()) is not None:
        raise BranchActive(operation, branch)


@dataclass(frozen=True)
class BranchBinding:
    """The branch that was active when a Kea client was built. A thread-pool worker does not inherit the context."""

    branch: Any

    def refuse(self, operation: str) -> None:
        """Raise BranchActive when the bound branch is set, or else when a branch is active now."""
        branch = self.branch if self.branch is not None else active_branch()
        if branch is not None:
            raise BranchActive(operation, branch)


def bind() -> BranchBinding:
    """Bind a Kea client to the branch that is active now, or to none."""
    return BranchBinding(active_branch())


def is_branchable(model: type[models.Model]) -> bool | None:
    """Keep every netbox_kea model in main (False), and defer (None) for every other model.

    A constant, so it cannot raise: netbox-branching treats a raising resolver as no answer and then
    makes a change-logged model such as Server branchable. Guard 2 in test_branching.py computes the
    relations that a delete in a branch reaches, and fails when one is outside the design. netbox-branching
    also calls this with historical models.
    """
    return False if model._meta.app_label == APP_LABEL else None


def register() -> None:
    """Register the resolver with netbox-branching and connect the plugin row receivers, from the plugin's ready()."""
    if not installed():
        return
    _validate_branching_version()
    _validate_response_middleware()
    from netbox_branching.utilities import register_branching_resolver

    register_branching_resolver(is_branchable)
    connect_branch_refusal()


def _refuse_save_in_branch(sender: Any, instance: Any, **kwargs: Any) -> None:
    refuse_in_branch(f"A save of {sender._meta.label} {instance.pk}")


def _refuse_delete_in_branch(sender: Any, instance: Any, **kwargs: Any) -> None:
    refuse_in_branch(f"A delete of {sender._meta.label} {instance.pk}")


def _refuse_owned_delete_in_branch(sender: Any, instance: Any, **kwargs: Any) -> None:
    if (branch := active_branch()) is None:
        return
    try:
        owned = instance.owned_object
    except ObjectDoesNotExist:
        raise BranchActive(f"A delete of {sender._meta.label} {instance.pk}", branch) from None
    raise BranchActive(
        f"A delete of {owned._meta.verbose_name} {owned}, which Kea Server {instance.server} owns,", branch
    )


def refusal_uid(model: type[models.Model]) -> str:
    """Return the dispatch_uid of the branch refusal receivers of *model*."""
    return f"{APP_LABEL}.refuse_in_branch.{model._meta.label}"


def connect_refusal(model: type[models.Model]) -> None:
    """Refuse a save or a delete of a *model* row in a branch.

    A pre_delete receiver disables Django's fast delete, so a queryset delete() reaches it too.
    """
    uid = refusal_uid(model)
    owned = model._meta.label == OWNERSHIP_LINK_LABEL
    pre_save.connect(_refuse_save_in_branch, sender=model, dispatch_uid=uid)
    pre_delete.connect(
        _refuse_owned_delete_in_branch if owned else _refuse_delete_in_branch, sender=model, dispatch_uid=uid
    )


def connect_branch_refusal() -> None:
    """Refuse a save or a delete of every netbox_kea row in a branch: the resolver keeps each model in main."""
    for model in apps.get_app_config(APP_LABEL).get_models():
        connect_refusal(model)


def plugin_owned(view_func: Callable[..., Any]) -> bool:
    """Return whether a resolved URL callback is defined inside netbox_kea."""
    return view_func.__module__.split(".")[0] == APP_LABEL


def unsafe_plugin_request(view_func: Callable[..., Any], method: str | None) -> bool:
    """Return whether branch policy refuses this callback and HTTP method."""
    return plugin_owned(view_func) and (method or "").upper() not in SAFE_METHODS


def mutation_form(view_func: Callable[..., Any]) -> bool:
    """Recognize change-form navigation from the view's gated Server action and its CRUD classes."""
    from netbox.views import generic

    view = getattr(view_func, "view_class", None) or getattr(view_func, "cls", None)
    return (
        plugin_owned(view_func)
        and isinstance(view, type)
        and (
            getattr(view, "server_action", None) == "change"
            or issubclass(
                view,
                (
                    generic.ObjectEditView,
                    generic.ObjectDeleteView,
                    generic.BulkEditView,
                    generic.BulkDeleteView,
                    generic.BulkImportView,
                ),
            )
        )
    )


def main_url() -> str:
    """Return the Server list on main: the explicit switch to main, with nothing taken from a request."""
    from netbox_branching.constants import QUERY_PARAM

    return f"{reverse('plugins:netbox_kea:server_list')}?{QUERY_PARAM}="


def selection_unusable(request: HttpRequest) -> bool:
    """Return whether a request without an active branch still selects one, in netbox-branching's precedence."""
    from netbox_branching.constants import COOKIE_NAME, QUERY_PARAM

    if QUERY_PARAM in request.GET:
        return bool(request.GET[QUERY_PARAM])
    return bool(request.COOKIES.get(COOKIE_NAME))


def _branch_refused_text(branch: Any) -> str:
    return (
        f"Branch {branch} is active. Kea servers, sync settings, IPAM ownership and DHCP Import Mappings come from "
        "main. Live Kea and import changes require main. Switch to main to make this change."
    )


_UNUSABLE_TEXT = (
    "The selected branch is not usable: it is unknown, merged, archived or not ready. "
    "netbox-kea refused the change, and nothing changed."
)


def _refusal(request: HttpRequest, text: str, code: str, htmx: Callable[[], HttpResponse]) -> HttpResponse:
    from utilities.api import is_api_request

    if is_api_request(request):
        return JsonResponse({"detail": text, "code": code}, status=HTTPStatus.CONFLICT)
    if request.htmx:  # type: ignore[attr-defined]
        response = htmx()
        response.status_code = HTTPStatus.CONFLICT
        return response
    return render(
        request,
        "netbox_kea/branch_refused.html",
        {"refusal": text, "main_url": main_url()},
        status=HTTPStatus.CONFLICT,
    )


def refuse_active_branch(request: HttpRequest, branch: Any) -> HttpResponse:
    """Answer a plugin change in a branch with 409; an HTMX page reloads in the branch and shows the message."""
    text = _branch_refused_text(branch)

    def htmx() -> HttpResponse:
        messages.error(request, text)
        return HttpResponseClientRefresh()

    return _refusal(request, text, BRANCH_WRITE_REFUSED, htmx)


def refuse_unusable_selection(request: HttpRequest) -> HttpResponse:
    """Answer a plugin change with an unusable branch selection with 409; an HTMX page goes to main."""

    def htmx() -> HttpResponse:
        messages.error(request, f"{_UNUSABLE_TEXT} The page now shows main.")
        return HttpResponseClientRedirect(main_url())

    return _refusal(request, _UNUSABLE_TEXT, BRANCH_SELECTION_UNUSABLE, htmx)


def _validate_branching_version() -> None:
    plugin: PluginConfig = apps.get_app_config(BRANCHING_APP_LABEL)
    version = plugin.version
    if Version(version) < Version(REQUIRED_BRANCHING_VERSION):
        raise ImproperlyConfigured(
            f"netbox-kea needs netbox-branching {REQUIRED_BRANCHING_VERSION} or later. Version {version} is installed."
        )


def _validate_response_middleware() -> None:
    if not installed():
        return
    refusal_seen = False
    for path in settings.MIDDLEWARE:
        middleware = import_string(path)
        if not isinstance(middleware, type):
            continue
        if issubclass(middleware, GZipMiddleware) and refusal_seen:
            raise ImproperlyConfigured(
                f"{path} must appear before netbox_kea.branching.BranchRefusalMiddleware in MIDDLEWARE. "
                "NetBox appends plugin middleware in PLUGINS order."
            )
        if issubclass(middleware, BranchRefusalMiddleware):
            refusal_seen = True


class BranchRefusalMiddleware:
    """Refuse plugin changes in a branch or with an unusable branch selection, and name the sources in a branch."""

    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]) -> None:
        _validate_response_middleware()
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        """Add the sources header to a plugin or GraphQL response in a branch, and disable its mutation controls."""
        response = self.get_response(request)
        branch = active_branch()
        match = getattr(request, "resolver_match", None)
        if branch is None or match is None:
            return response
        if plugin_owned(match.func) or match.view_name == "graphql":
            response[SOURCES_HEADER] = f"kea=live; plugin=main; branch={branch.schema_id}"
        if (
            plugin_owned(match.func)
            and not response.streaming
            and response.get("Content-Type", "").split(";", 1)[0] == "text/html"
        ):
            if response.get("Content-Encoding", "identity").strip().lower() not in ("", "identity"):
                raise ImproperlyConfigured(
                    "HTML must remain unencoded before netbox_kea.branching.BranchRefusalMiddleware "
                    "disables mutation controls. Place response encoders before it in MIDDLEWARE."
                )
            from .branch_controls import disable_mutations

            content = disable_mutations(
                request, response.content.decode(response.charset), _branch_refused_text(branch)
            )
            if content is not None:
                response.content = content
                response.headers.pop("Content-Length", None)
        return response

    def process_view(
        self, request: HttpRequest, view_func: Callable[..., Any], view_args: Any, view_kwargs: Any
    ) -> HttpResponse | None:
        """Refuse an unsafe method on a plugin-owned callback before the view runs."""
        if not installed() or not plugin_owned(view_func):
            return None
        if not unsafe_plugin_request(view_func, request.method):
            return None
        branch = active_branch()
        if branch is not None:
            return refuse_active_branch(request, branch)
        if selection_unusable(request):
            return refuse_unusable_selection(request)
        return None

    def process_exception(self, request: HttpRequest, exception: Exception) -> HttpResponse | None:
        """Render BranchActive as the same 409."""
        if isinstance(exception, BranchActive):
            return refuse_active_branch(request, exception.branch)
        return None

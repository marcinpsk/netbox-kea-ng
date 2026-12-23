# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
import sys

from django.db import models
from django.urls import get_resolver
from ipam.models import VRF, IPAddress
from netbox_branching.merge_strategies.squash import SquashMergeStrategy
from netbox_branching.models import Branch
from netbox_branching.models import changes as native_changes

from netbox_kea import forms
from netbox_kea.tests import conftest
from tests.ui import conftest as ui_conftest
from utilities.testing import ViewTestCases

from . import reservations

# ruleid: kea-foreign-private-attribute
Branch._kea_mapping_actions = True
# ruleid: kea-foreign-private-attribute
native_changes._restore_changelog_timestamps = wrap(native_changes._restore_changelog_timestamps)


def collapse(changes, logger):
    # ruleid: kea-foreign-private-attribute
    collapsed, _ = SquashMergeStrategy._collapse_changes(changes, logger)
    return collapsed


def lazy_import():
    import django.db.models.signals as signals

    # ruleid: kea-foreign-private-attribute
    return signals._private_state


def lazy_from_import():
    from core import signals

    # ruleid: kea-foreign-private-attribute
    signals._signals_received.pre_delete = set()


def aliased_imports():
    import django.forms.formsets as netbox_kea
    import netbox_kea.forms as kea_forms

    # ruleid: kea-foreign-private-attribute
    total = netbox_kea._total_form_count
    # ok: kea-foreign-private-attribute
    form = kea_forms._LeaseEditForm
    return total, form


def shadowed_by_a_parameter(models):
    # ok: kea-foreign-private-attribute
    return models._private_helper


def shadowed_by_a_local_name(load):
    models = load()
    # ok: kea-foreign-private-attribute
    return models._private_helper


def allowed(model, row, instance):
    # ok: kea-foreign-private-attribute
    label = IPAddress._meta.label
    # ok: kea-foreign-private-attribute
    rows = VRF._base_manager.using("default")
    # ok: kea-foreign-private-attribute
    other = models.Model._default_manager
    # ok: kea-foreign-private-attribute
    adding = instance._state.adding
    # ok: kea-foreign-private-attribute
    name = model._meta.model_name
    # ok: kea-foreign-private-attribute
    changed = row._replace(name="x")
    # ok: kea-foreign-private-attribute
    form = forms._LeaseEditForm
    # ok: kea-foreign-private-attribute
    reader = reservations._private_reader
    return label, rows, other, adding, name, changed, form, reader


class Holder:
    def method(self):
        # ok: kea-foreign-private-attribute
        return self._value


def test_shapes(request, response, fixture, storage):
    # ruleid: kea-foreign-private-attribute
    frame = sys._getframe()
    # ruleid: kea-foreign-private-attribute
    request._messages = storage
    # ruleid: kea-foreign-private-attribute
    shown = list(response.wsgi_request._messages)
    # ruleid: kea-foreign-private-attribute
    response._content = b"{}"
    # ruleid: kea-foreign-private-attribute
    get_resolver()._populate()
    # ruleid: kea-foreign-private-attribute
    marker = conftest._plugin_cache_hygiene._fixture_function_marker
    # ruleid: kea-foreign-private-attribute
    unwrap = getattr(fixture, "_get_wrapped_function", None)
    # ok: kea-foreign-private-attribute
    hygiene = conftest._plugin_cache_hygiene
    # ok: kea-foreign-private-attribute
    ui_conftest._delete_created_login_objects(request)
    # ok: kea-foreign-private-attribute
    own = getattr(fixture, "_own_helper", None)
    return frame, shown, marker, unwrap, hygiene, own


class ServerViewTestCase(ViewTestCases.PrimaryObjectViewTestCase):
    def test_edit(self):
        # ruleid: kea-foreign-private-attribute
        server = self._get_queryset().first()
        # ruleid: kea-foreign-private-attribute
        return self._get_url("edit", server)

    def test_teardown(self):
        # ruleid: kea-foreign-private-attribute
        for database in self._databases_names(include_mirrors=False):
            # ruleid: kea-foreign-private-attribute
            super()._fixture_teardown()

    def test_own_helpers(self, response):
        # ok: kea-foreign-private-attribute
        return self._messages(response), self._content

    def test_own_getattr(self, response):
        # ok: kea-foreign-private-attribute
        own = getattr(self, "_content", None)
        # ruleid: kea-foreign-private-attribute
        return own, getattr(response, "_content", None)

    @classmethod
    def own_class_getattr(cls):
        # ok: kea-foreign-private-attribute
        return getattr(cls, "_content", None)

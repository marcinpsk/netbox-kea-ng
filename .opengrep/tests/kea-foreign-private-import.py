# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
# ruleid: kea-foreign-private-import
from netbox_branching.utilities import _get_tracked_branch_aliases
# ruleid: kea-foreign-private-import
from core.signals import _signals_received
# ruleid: kea-foreign-private-import
from netbox_branching.models.changes import _restore_changelog_timestamps as restore
# ruleid: kea-foreign-private-import
from django.forms.models import (
    ModelForm,
    _get_foreign_key,
)
# ok: kea-foreign-private-import
from urllib.parse import urlencode as _urlencode
# ok: kea-foreign-private-import
from netbox_branching.utilities import activate_branch, supports_branching
# ok: kea-foreign-private-import
from netbox import __version__
# ruleid: kea-private-name-import
from netbox_kea.views._base import _client_or_refusal
# ruleid: kea-private-name-import
from ._base import _run_change
# ok: kea-foreign-private-import
from . import _base


def lazy():
    # ruleid: kea-foreign-private-import
    from netbox_branching.utilities import _get_tracked_branch_aliases

    return _get_tracked_branch_aliases()

# ruleid: kea-foreign-private-import
from django.db.models._internal import Collector
# ruleid: kea-foreign-private-import
import _thread
# ruleid: kea-foreign-private-import
import django.utils._os as os_helpers
# ok: kea-foreign-private-import
from __future__ import annotations
# ok: kea-foreign-private-import
import django.utils.functional as _functional
# ruleid: kea-foreign-private-import
from django.test.client import _MonkeyPatchedWSGIResponse
# ruleid: kea-foreign-private-import
from _pytest.fixtures import FixtureFunctionDefinition
# ok: kea-foreign-private-import
from tests.conftest import _record_created_server_ids
# ok: kea-foreign-private-import
from tests.ui.conftest import _delete_created_login_objects as delete_login_objects
# ok: kea-foreign-private-import
import tests._helpers

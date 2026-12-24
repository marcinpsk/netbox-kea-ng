# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""The NetBox URLs, and the plugin URLs again under the ``netbox_kea`` namespace.

NetBox's view test cases reverse ``<app_label>:<model>_<action>``, but NetBox serves a plugin view under
``plugins:<app_label>``. The second include gives the same paths under the name that the test cases reverse.
NetBox's include comes first, so a request still resolves to the ``plugins:netbox_kea`` name.
"""

from django.conf import settings
from django.urls import include, path
from netbox.urls import urlpatterns as netbox_urlpatterns

from netbox_kea import NetBoxKeaConfig
from netbox_kea import urls as kea_urls

urlpatterns = [
    *netbox_urlpatterns,
    path(
        f"{settings.BASE_PATH}plugins/{NetBoxKeaConfig.base_url}/",
        include((kea_urls.urlpatterns, "netbox_kea")),
    ),
]

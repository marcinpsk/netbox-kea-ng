# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""No netbox_kea class overrides a private method of a class of another package (ADR 0017)."""

import importlib
import inspect
import pkgutil

from django.test import SimpleTestCase

import netbox_kea


def _ours(cls: type) -> bool:
    return cls.__module__ == "netbox_kea" or cls.__module__.startswith("netbox_kea.")


def _foreign_private_overrides() -> list[str]:
    """Return each private method that a netbox_kea class body defines and a base of another package also defines."""
    found: set[str] = set()
    for info in pkgutil.walk_packages(netbox_kea.__path__, "netbox_kea."):
        if ".tests" in info.name or ".migrations" in info.name:
            continue
        module = importlib.import_module(info.name)
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if not _ours(cls):
                continue
            foreign = [base for base in cls.__mro__ if not _ours(base)]
            for owner in filter(_ours, cls.__mro__):
                for name, value in vars(owner).items():
                    if not name.startswith("_") or name.startswith("__"):
                        continue
                    # Only a method written in this class body under this name: the enum metaclass copies functions.
                    function = value.__func__ if isinstance(value, (classmethod, staticmethod)) else value
                    if not inspect.isfunction(function) or function.__qualname__ != f"{owner.__qualname__}.{name}":
                        continue
                    found.update(
                        f"{owner.__module__}.{owner.__qualname__}.{name} overrides {base.__module__}.{base.__qualname__}"
                        for base in foreign
                        if name in vars(base)
                    )
    return sorted(found)


class ForeignPrivateOverrideTest(SimpleTestCase):
    maxDiff = None

    def test_no_class_overrides_a_private_method_of_another_package(self):
        self.assertEqual(_foreign_private_overrides(), [])

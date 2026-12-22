# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""No netbox_kea class overrides a private method of a class of another package (ADR 0017).

Limits: properties, nested classes, a wrapper that loses the qualified name of its method, and a private attribute
read through ``self`` are not seen.
"""

import importlib
import inspect
import pkgutil
from collections.abc import Iterator
from types import ModuleType

from django import forms
from django.test import SimpleTestCase

import netbox_kea


def _ours(cls: type) -> bool:
    return cls.__module__ == "netbox_kea" or cls.__module__.startswith("netbox_kea.")


def _modules() -> Iterator[ModuleType]:
    """Yield the root package and each module of it, without the tests and the migrations."""
    yield netbox_kea
    for info in pkgutil.walk_packages(netbox_kea.__path__, "netbox_kea."):
        if ".tests" not in info.name and ".migrations" not in info.name:
            yield importlib.import_module(info.name)


def _private_overrides(cls: type) -> set[str]:
    """Return each private method of a netbox_kea class in the MRO of *cls* that a later foreign base defines."""
    found: set[str] = set()
    mro = cls.__mro__
    for index, owner in enumerate(mro):
        if not _ours(owner):
            continue
        for name, value in vars(owner).items():
            if not name.startswith("_") or name.startswith("__"):
                continue
            # Only a method written in this class body under this name: the enum metaclass copies functions.
            function = value.__func__ if isinstance(value, (classmethod, staticmethod)) else value
            if not inspect.isfunction(function) or function.__qualname__ != f"{owner.__qualname__}.{name}":
                continue
            found.update(
                f"{owner.__module__}.{owner.__qualname__}.{name} overrides {base.__module__}.{base.__qualname__}"
                for base in mro[index + 1 :]
                if not _ours(base) and name in vars(base)
            )
    return found


def _foreign_private_overrides() -> list[str]:
    found: set[str] = set()
    for module in _modules():
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if _ours(cls):
                found |= _private_overrides(cls)
    return sorted(found)


class _LocalMixin:
    def _post_clean(self):
        pass


class ForeignPrivateOverrideTest(SimpleTestCase):
    maxDiff = None

    def test_no_class_overrides_a_private_method_of_another_package(self):
        self.assertEqual(_foreign_private_overrides(), [])

    def test_the_scan_includes_the_root_package(self):
        self.assertIn("netbox_kea", [module.__name__ for module in _modules()])

    def test_a_local_method_counts_only_before_the_foreign_base_in_the_mro(self):
        class LocalFirst(_LocalMixin, forms.Form):
            pass

        class ForeignFirst(forms.Form, _LocalMixin):
            pass

        self.assertEqual(
            _private_overrides(LocalFirst),
            {f"{__name__}._LocalMixin._post_clean overrides django.forms.forms.BaseForm"},
        )
        self.assertEqual(_private_overrides(ForeignFirst), set())

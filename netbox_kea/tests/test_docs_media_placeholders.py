# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""scripts/docs_media_placeholders.py on a temporary documentation root."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPOSITORY_ROOT / "scripts" / "docs_media_placeholders.py"
_PNG = b"\x89PNG\r\n\x1a\n"


def _docs(root: Path, pages: dict[str, str]) -> Path:
    for name, body in pages.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(body, encoding="utf-8")
    return root


def _run(docs: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(docs), "--config", str(REPOSITORY_ROOT / "mkdocs.yml")],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


def _files(docs: Path) -> dict[str, bytes]:
    return {path.relative_to(docs).as_posix(): path.read_bytes() for path in sorted(docs.rglob("*")) if path.is_file()}


def test_each_shown_screenshot_and_recording_gets_an_empty_file(tmp_path: Path) -> None:
    docs = _docs(
        tmp_path,
        {
            "index.md": (
                "![Leases](assets/screenshots/leases-light.png#only-light)\n"
                '![Leases](assets/screenshots/leases-dark.png#only-dark "Not a.png path")\n'
                "![Subnets][subnets]\n\n"
                "  [subnets]: <assets/screenshots/subnets-light.png>\n"
            ),
            "guide/sync.md": "![Sync](../assets/recordings/sync-lease.png)\n",
            "note.md": (
                "!!! note\n\n    ![Subnets](assets/screenshots/subnets-dark.png)\n\n"
                "??? tip\n\n    !!! note\n\n        ![Status](assets/screenshots/server-status-light.png)\n\n"
                "- !!! note\n\n        ![Switch](assets/screenshots/server-switch-light.png)\n\n"
                "!!! note\n\n\t![Edit](assets/screenshots/lease-edit-light.png)\n"
            ),
        },
    )

    result = _run(docs)

    assert result.returncode == 0, result.stderr
    assert result.stdout == "Wrote 8 empty placeholder files.\n"
    assert _files(docs) == {
        "assets/recordings/sync-lease.png": b"",
        "assets/screenshots/lease-edit-light.png": b"",
        "assets/screenshots/leases-dark.png": b"",
        "assets/screenshots/leases-light.png": b"",
        "assets/screenshots/server-status-light.png": b"",
        "assets/screenshots/server-switch-light.png": b"",
        "assets/screenshots/subnets-dark.png": b"",
        "assets/screenshots/subnets-light.png": b"",
        "guide/sync.md": (docs / "guide" / "sync.md").read_bytes(),
        "index.md": (docs / "index.md").read_bytes(),
        "note.md": (docs / "note.md").read_bytes(),
    }


def test_a_captured_file_keeps_its_content(tmp_path: Path) -> None:
    docs = _docs(tmp_path, {"index.md": "![Leases](assets/screenshots/leases-light.png)\n"})
    (docs / "assets" / "screenshots").mkdir(parents=True)
    (docs / "assets" / "screenshots" / "leases-light.png").write_bytes(_PNG)

    result = _run(docs)

    assert result.returncode == 0, result.stderr
    assert result.stdout == "Wrote 0 empty placeholder files.\n"
    assert (docs / "assets" / "screenshots" / "leases-light.png").read_bytes() == _PNG


def test_an_image_outside_the_captures_stays_missing(tmp_path: Path) -> None:
    # zensical must still report these: no capture, no image file, and an image in each kind of code block.
    docs = _docs(
        tmp_path,
        {
            "index.md": (
                "![Logo](assets/logo.png)\n"
                "![Help](assets/screenshots/help.md)\n"
                "![Remote](https://example.com/assets/screenshots/a.png)\n\n"
                "```markdown\n![Example](assets/screenshots/example.png)\n```\n\n"
                "    ![Indented](assets/screenshots/indented.png)\n\n"
                "!!! example\n\n        ![Admonition code](assets/screenshots/admonition-code.png)\n\n"
                "!!! example\n        ![Header code](assets/screenshots/header-code.png)\n"
            )
        },
    )

    result = _run(docs)

    assert result.returncode == 0, result.stderr
    assert result.stdout == "Wrote 0 empty placeholder files.\n"
    assert list(_files(docs)) == ["index.md"]


def test_a_directory_that_does_not_exist_is_a_usage_error(tmp_path: Path) -> None:
    result = _run(tmp_path / "missing")

    assert result.returncode == 2
    assert "is not a directory" in result.stderr

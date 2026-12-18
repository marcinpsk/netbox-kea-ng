#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""Write an empty file for each captured screenshot or recording that a page shows as a Markdown image.

`zensical build --strict` fails on a Markdown image that does not exist, and only docs-build.yml captures the
media. With these placeholders, the build checks the links between the pages without the captures. A file that
exists keeps its content. scripts/check_docs_media.py refuses an empty capture.

Limit: a misspelled capture name also gets a placeholder. The build in docs-build.yml finds it.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from check_docs_media import CAPTURE_DIRECTORIES, MEDIA
from markdown_it import MarkdownIt

#: The image formats that the documentation media suite writes.
_IMAGE_SUFFIXES = (".png", ".gif")
#: The first line of an admonition (`!!!`) or a details block (`???`), with its indent and list marker.
_BLOCK_HEADER = re.compile(r"( *)((?:[-*+]|\d+\.) +)?(?:!!!|\?\?\?\+?) ")


def _unindent_blocks(lines: list[str]) -> list[str]:
    """Move the content of each admonition and details block one indent level left, as Python-Markdown reads it."""
    unindented, index = [], 0
    while index < len(lines):
        header = _BLOCK_HEADER.match(lines[index])
        unindented.append(lines[index])
        index += 1
        if header:
            # A blank line ends the header paragraph, which an indented line would continue in CommonMark.
            unindented.append("")
            content, block = " " * (len(header[1]) + (8 if header[2] else 4)), []
            while index < len(lines) and (not lines[index].strip() or lines[index].startswith(content)):
                block.append(lines[index].removeprefix("    "))
                index += 1
            unindented.extend(_unindent_blocks(block))
    return unindented


def _images(markdown: str) -> list[str]:
    """Return the destination of each Markdown image; an image in a code block is text."""
    # CommonMark reads the indented content of an admonition as an indented code block.
    markdown = "\n".join(_unindent_blocks(markdown.expandtabs(4).splitlines()))
    return [
        str(child.attrGet("src"))
        for token in MarkdownIt("commonmark").parse(markdown)
        for child in token.children or ()
        if child.type == "image"
    ]


def placeholders(docs_dir: Path) -> list[Path]:
    """Write an empty file for each shown capture that does not exist; return the files that it wrote."""
    root = docs_dir.resolve()
    captures = tuple(root / MEDIA / directory for directory in CAPTURE_DIRECTORIES)
    written = set()
    for page in sorted(root.rglob("*.md")):
        for source in _images(page.read_text(encoding="utf-8")):
            url = urlsplit(source)
            if url.scheme or url.netloc or not url.path:
                continue
            # zensical resolves a rooted destination from the documentation root.
            base = root if url.path.startswith("/") else page.parent
            image = (base / unquote(url.path).lstrip("/")).resolve()
            if image.parent in captures and image.suffix in _IMAGE_SUFFIXES and not image.exists():
                image.parent.mkdir(parents=True, exist_ok=True)
                image.touch()
                written.add(image)
    return sorted(written)


def main(argv: list[str] | None = None) -> int:
    """Write the placeholders and print their count."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("docs_dir", type=Path, help="the documentation root, docs/guide")
    arguments = parser.parse_args(argv)
    if not arguments.docs_dir.is_dir():
        parser.error(f"{arguments.docs_dir} is not a directory")
    written = placeholders(arguments.docs_dir)
    sys.stdout.write(f"Wrote {len(written)} empty placeholder files.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

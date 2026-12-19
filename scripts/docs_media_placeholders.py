#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
# SPDX-License-Identifier: Apache-2.0
"""Write an empty file for each captured screenshot or recording that a page shows as an image.

`zensical build --strict` fails on a Markdown image that does not exist, and only docs-build.yml captures the
media. With these placeholders, the build checks the links between the pages without the captures. A file that
exists keeps its content. scripts/check_docs_media.py refuses an empty capture.

The pages are rendered with Python-Markdown and the `markdown_extensions` of mkdocs.yml, as zensical renders them,
so an image in a code block is text and an image in an admonition is an image.

Limit: a misspelled capture name also gets a placeholder. The build in docs-build.yml finds it.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import markdown
import yaml
from check_docs_media import CAPTURE_DIRECTORIES, MEDIA, media_sources

#: The image formats that the documentation media suite writes.
_IMAGE_SUFFIXES = (".png", ".gif")


def _renderer(config: Path) -> markdown.Markdown:
    """Return a Python-Markdown renderer with the `markdown_extensions` of *config*."""
    names, options = [], {}
    for entry in yaml.safe_load(config.read_text(encoding="utf-8"))["markdown_extensions"]:
        name, settings = next(iter(entry.items())) if isinstance(entry, dict) else (entry, None)
        names.append(name)
        options[name] = settings or {}
    return markdown.Markdown(extensions=names, extension_configs=options)


def placeholders(docs_dir: Path, config: Path) -> list[Path]:
    """Write an empty file for each shown capture that does not exist; return the files that it wrote."""
    root = docs_dir.resolve()
    captures = tuple(root / MEDIA / directory for directory in CAPTURE_DIRECTORIES)
    renderer = _renderer(config)
    written = set()
    for page in sorted(root.rglob("*.md")):
        for source in media_sources(renderer.reset().convert(page.read_text(encoding="utf-8"))):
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
    parser.add_argument("--config", type=Path, default=Path("mkdocs.yml"), help="the site configuration (mkdocs.yml)")
    arguments = parser.parse_args(argv)
    if not arguments.docs_dir.is_dir():
        parser.error(f"{arguments.docs_dir} is not a directory")
    written = placeholders(arguments.docs_dir, arguments.config)
    sys.stdout.write(f"Wrote {len(written)} empty placeholder files.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

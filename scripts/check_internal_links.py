#!/usr/bin/env python3
"""Check that relative links in a built Astro site resolve to output files.

The site is static, so a broken internal link is a deploy-time fact, not a
runtime unknown. This walks ``dist/`` and resolves ``href``/``src`` values the
same way a static file server does: absolute paths against the output root,
relative paths against the page that contains them, and directory paths to
``index.html``.
"""

from __future__ import annotations

import argparse
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

SKIP_SCHEMES = ("http", "https", "mailto", "tel", "javascript", "data")


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        for key in ("href", "src"):
            value = values.get(key)
            if value:
                self.links.append(value)


def resolve_target(page: Path, raw: str, root: Path) -> Path | None:
    """Return the output file a link should resolve to, or None when it is external."""
    raw = raw.strip()
    if not raw or raw.startswith("#"):
        return None
    parsed = urlsplit(raw)
    if parsed.scheme.lower() in SKIP_SCHEMES or parsed.netloc:
        return None
    path = parsed.path
    if not path:
        return None
    if path.startswith("/"):
        candidate = root / path.lstrip("/")
    else:
        candidate = page.parent / path
    candidate = candidate.resolve()
    if candidate.is_dir():
        candidate = candidate / "index.html"
    elif not candidate.exists() and not candidate.suffix:
        for suffix in (".html", "/index.html"):
            alt = Path(str(candidate) + suffix)
            if alt.exists():
                candidate = alt
                break
    return candidate


def scan(root: Path) -> list[tuple[Path, str, Path]]:
    broken: list[tuple[Path, str, Path]] = []
    for page in sorted(root.rglob("*.html")):
        parser = LinkParser()
        try:
            parser.feed(page.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            continue
        for raw in parser.links:
            target = resolve_target(page, raw, root)
            if target is not None and not target.exists():
                broken.append((page, raw, target))
    return broken


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path("dist"))
    args = parser.parse_args(argv)
    if not args.root.is_dir():
        print(f"error: {args.root} is not a directory; run the build first", file=sys.stderr)
        return 2
    broken = scan(args.root)
    if broken:
        for page, raw, target in broken:
            print(f"BROKEN {page.relative_to(args.root)} -> {raw} (resolved {target})", file=sys.stderr)
        print(f"internal-links: {len(broken)} broken", file=sys.stderr)
        return 1
    print(f"internal-links: OK ({args.root})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Verify a PTK documentation download offline with python -I verify_site.py [DIRECTORY].

Use a trusted copy of this script and SHA256SUMS. The manifest detects changes
to the files it lists, but cannot authenticate its own source. This check
does not execute JavaScript, contact a server or follow external links.
"""

import argparse
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


_CHAPTERS = {"first-steps", "latency", "platforms", "troubleshooting"}
# PTK recorded a summary for each minor version, plus these patch releases.
_PATCHES = {12: 1, 14: 1, 15: 1, 17: 1, 19: 1, 21: 1, 22: 1, 23: 1, 24: 1, 27: 7, 28: 1, 29: 1}
_HISTORY = {(1, minor, patch) for minor in range(30) for patch in range(_PATCHES.get(minor, 0) + 1)}
_VERSION = re.compile(r"(\d+)\.(\d+)\.(\d+)\.html")
_TABLES = {"steps": (472, "id"), "tests": (5883, "group")}


def _files(root):
    """Check the complete flat inventory before interpreting any of its contents."""

    if root.is_symlink() or not root.is_dir():
        raise ValueError("Expected an ordinary documentation directory")
    files = {}
    for path in root.iterdir():

        if path.name == ".git":
            continue

        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Expected only regular files at the site root. Check {path.name}")
        files[path.name] = path

    if "SHA256SUMS" not in files:
        raise ValueError("Missing SHA256SUMS")
    manifest = files.pop("SHA256SUMS").read_text(encoding="utf-8")
    data = {}
    for line in manifest.splitlines():
        entry = re.fullmatch(r"([0-9a-f]{64}) [ *]([^/\\\r\n]+)", line)

        if not entry or entry[2] not in files or entry[2] in data:
            raise ValueError("Invalid, missing or duplicate SHA256SUMS entry")
        name = entry[2]
        data[name] = files[name].read_bytes()

        if sha256(data[name]).hexdigest() != entry[1]:
            raise ValueError(f"SHA-256 mismatch for {name}")

    if files.keys() != data.keys():
        raise ValueError(f"Files outside SHA256SUMS: {sorted(files.keys() - data.keys())}")
    required = {"index.html", "1.29.0.html", "1.29.1.html", "steps.html", "steps.js", "tests.html", "tests.js"}

    if missing := required - data.keys():
        raise ValueError(f"Missing site files: {sorted(missing)}")

    return data


class _Page(HTMLParser):
    def __init__(self, name, content):
        super().__init__()
        self.name = name
        self.ids = set()
        self.sections = set()
        self.links = []
        self.scripts = set()
        self.feed(content.decode("utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:

            if key == "id":

                if not value or value in self.ids or re.search(r"\s", value):
                    raise ValueError(f"Empty, invalid or duplicate id in {self.name}")
                self.ids.add(value)

                if tag == "section":
                    self.sections.add(value)
            elif key in {"href", "src"}:

                if not value:
                    raise ValueError(f"Empty {key} in {self.name}")
                self.links.append((tag, key, value))

    def check_links(self, files, pages):
        for tag, key, link in self.links:
            url = urlsplit(link)

            if url.scheme in {"http", "https", "mailto"} and key == "href" and tag == "a":
                continue
            path = unquote(url.path, errors="strict").removeprefix("./")
            target = path or ("index.html" if url.path == "./" else self.name)

            if url.scheme or url.netloc or (target != "SHA256SUMS" and target not in files):
                raise ValueError(f"Invalid local destination in {self.name}: {link}")

            if url.fragment and (target not in pages or
                                 unquote(url.fragment, errors="strict") not in pages[target].ids):
                raise ValueError(f"Missing fragment in {self.name}: {link}")

            if tag == "script" and key == "src":
                self.scripts.add(target)


def _rows(content, name, minimum, key):
    """Parse only the fixed data assignment. Never load a script as executable code."""
    source = content.decode("utf-8")
    prefix = "window.PTK_ROWS = "

    if not source.startswith(prefix) or not source.endswith(";\n"):
        raise ValueError(f"Unexpected data assignment in {name}.js")
    rows = json.loads(source[len(prefix):-2])

    if not isinstance(rows, list) or len(rows) < minimum:
        raise ValueError(f"Expected at least {minimum} rows in {name}.js")
    for index, row in enumerate(rows, 1):

        if not isinstance(row, dict) or not all(isinstance(row.get(field), str) and row[field].strip()
                                                for field in (key, "title", "description")):
            raise ValueError(f"Invalid {name} row {index}")

    if key == "id" and len({row[key] for row in rows}) != len(rows):
        raise ValueError("Duplicate step identifiers")

    return len(rows)


def verify(root: Path) -> dict:
    """Check file hashes, HTML navigation, chapters, release history and catalogue data."""
    files = _files(Path(root))
    pages = {name: _Page(name, content) for name, content in files.items() if name.endswith(".html")}
    versions = {tuple(map(int, match.groups())): name for name in pages if (match := _VERSION.fullmatch(name))}
    newest = versions[max(versions)]
    if max(versions) >= (1, 29, 2):
        missing = {"api-" + name for name in versions.values()} - pages.keys()
        if missing:
            raise ValueError(f"Missing API references: {sorted(missing)}")


    if files["index.html"] != files[newest]:
        raise ValueError(f"index.html must match the newest manual, {newest}")
    for page in pages.values():
        page.check_links(files, pages)
    notes = {release: "what-changed-in-" + "".join(map(str, release)) for release in _HISTORY.union(versions)}
    for version, name in versions.items():
        page = pages[name]

        if missing := _CHAPTERS - page.ids:
            raise ValueError(f"Missing chapters in {name}: {sorted(missing)}")
        expected = {target for release, target in notes.items() if release <= version}

        if missing := expected - page.sections:
            raise ValueError(f"Missing release sections in {name}: {sorted(missing)}")

        if later := (set(notes.values()) - expected) & page.sections:
            raise ValueError(f"Unexpected later release sections in {name}: {sorted(later)}")
    report = {"files": len(files), "versions": len(versions), "latest": newest.removesuffix(".html")}
    for name, (minimum, field) in _TABLES.items():
        filename = name + ".js"

        if filename not in pages[name + ".html"].scripts:
            raise ValueError(f"Missing script reference to {filename}")
        report[name] = _rows(files[filename], name, minimum, field)

    return report


def main(argv=None):
    """Report a compact summary or fail with the first inconsistent item."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path(__file__).resolve().parent)
    args = parser.parse_args(argv)
    try:
        report = verify(args.directory)
    except (OSError, ValueError, RecursionError) as error:
        print(f"Verification failed. {error}", file=sys.stderr)

        return 1
    print("Verified {files} files and {versions} manuals, {steps} steps and {tests} checks. "
          "Latest PTK version {latest}.".format(**report))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

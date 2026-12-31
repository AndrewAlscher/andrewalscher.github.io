#!/usr/bin/env python3
"""Verify a PTK documentation download offline with python -I verify_site.py [DIRECTORY].

Use a trusted copy of this script and SHA256SUMS. The manifest detects changes
to the files it lists, but cannot authenticate its own source. This check
does not execute JavaScript, contact a server or follow external links.
"""

import argparse
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import parse_qs, unquote, urlsplit


_CHAPTERS = {"first-steps", "latency", "platforms", "troubleshooting"}
# PTK recorded a summary for each minor version, plus these patch releases.
_PATCHES = {12: 1, 14: 1, 15: 1, 17: 1, 19: 1, 21: 1, 22: 1, 23: 1, 24: 1, 27: 7, 28: 1, 29: 9, 48: 24}
_HISTORY = {(1, minor, patch) for minor in range(49) for patch in range(_PATCHES.get(minor, 0) + 1)}
_RELEASE_PAGES = {v: "release-" + ".".join(map(str, v)) + ".html" for v in _HISTORY if v < (1, 29, 0)}
_VERSION = re.compile(r"(\d+)\.(\d+)\.(\d+)\.html")
_TABLES = {"steps": (1357, "id"), "tests": (14024, "group")}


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


def _release_labels(versions):
    """Match compact historical anchors to exact published versions, including newly added manuals."""
    labels = {"".join(map(str, version)): ".".join(map(str, version)) for version in versions}
    if len(labels) != len(versions):
        raise ValueError("Ambiguous release anchors")
    return labels


class _Page(HTMLParser):
    def __init__(self, name, content, release_labels):
        super().__init__()
        self.name = name
        self.release_labels = release_labels
        self.ids = set()
        self.sections = set()
        self.links = []
        self.scripts = set()
        self.editions = []
        self.in_editions = False
        self.catalogue_links = []
        self.catalogue_counts = {}
        self.catalogue = None
        self.release = None
        self.feed(content.decode("utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "section":
            section = dict(attrs).get("id", "")
            self.release = section.removeprefix("what-changed-in-") if section.startswith("what-changed-in-") else None
        if tag == "select":
            self.in_editions = dict(attrs).get("id") == "editions"
        elif tag == "option" and self.in_editions:
            self.editions.append(dict(attrs))
        elif tag == "a":
            url = urlsplit(dict(attrs).get("href") or "")
            path = unquote(url.path, errors="strict").removeprefix("./")
            if path in ("steps.html", "tests.html"):
                query = parse_qs(url.query, keep_blank_values=True)
                self.catalogue = path.removesuffix(".html")
                if self.release is not None:
                    if query.get("v") != [self.release_labels.get(self.release)]:
                        raise ValueError(f"Wrong catalogue edition in {self.name}")
                else:
                    self.catalogue_links.append((self.catalogue, query.get("v")))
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

    def handle_endtag(self, tag):
        if tag == "section":
            self.release = None
        if tag == "select":
            self.in_editions = False
        elif tag == "a":
            self.catalogue = None

    def handle_data(self, data):
        if self.catalogue and (match := re.match(r"\s*([0-9][0-9,]*)\s+", data)):
            count = int(match[1].replace(",", ""))
            if self.catalogue_counts.setdefault(self.catalogue, count) != count:
                raise ValueError(f"Conflicting catalogue counts in {self.name}")

    def check_catalogues(self, version, counts):
        """Check both entry tabs, release filters and visible counts for the selected edition."""
        if {name for name, _ in self.catalogue_links} != counts.keys():
            raise ValueError(f"Missing catalogue navigation in {self.name}")
        if any(selected != [version] for _, selected in self.catalogue_links):
            raise ValueError(f"Wrong catalogue edition in {self.name}")
        if not self.name.startswith("api-") and self.catalogue_counts != counts:
            raise ValueError(f"Wrong catalogue counts in {self.name}")

    def check_links(self, files, pages):
        self.scripts.clear()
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

        if name == "tests":
            more = row.get("additionalFunctions", [])
            if not isinstance(more, list) or ("additionalFunctions" in row and not more):
                raise ValueError(f"Invalid test functions in row {index}")
            names = [row.get("function"), *more]
            pattern = {"Archive scripts": r"test_[a-z0-9_]+[.]sh", "Terraform plans": r"[a-z][a-z0-9_]*"}.get(
                row["group"], r"test_[A-Za-z0-9_]+|Test[A-Za-z]+")
            if (not all(isinstance(item, str) and re.fullmatch(pattern, item)
                        for item in names) or names != sorted(set(names), key=str.casefold)):
                raise ValueError(f"Invalid test functions in row {index}")

    if key == "id" and len({row[key] for row in rows}) != len(rows):
        raise ValueError("Duplicate task identifiers")

    return rows


def _check_editions(pages, notes, tables, report):
    """Reconstruct edition totals from the offline rows, including retired tests only in their own releases."""
    versions = sorted(notes)
    labels = [".".join(map(str, v)) for v in versions]
    counts = {label: dict.fromkeys(tables, 0) for label in labels}
    for name, rows in tables.items():
        latest = 0
        for row in rows:
            bits = row.get("editions")
            if not isinstance(bits, str) or len(bits) != len(labels) or not re.fullmatch("[01]*1[01]*", bits):
                raise ValueError(f"Invalid edition membership in {name}.js")
            latest += bits[-1] == "1"
            if name == "tests" and row["group"] == "Infrastructure checks":
                continue
            for label, bit in zip(labels, bits):
                counts[label][name] += bit == "1"
        if latest < _TABLES[name][0]:
            raise ValueError(f"Incomplete current edition in {name}.js")
        # The completeness minimum covers all cards, but the badge counts tests only.
        report[name] = counts[labels[-1]][name]

    # Infrastructure summaries are excluded from the test badges. Check each
    # edition against its tasks so missing or swapped summaries remain visible.
    if "steps" in tables and "tests" in tables:
        def membership(rows):
            return Counter((version, row["title"]) for row in rows
                           for version, bit in zip(labels, row["editions"]) if bit == "1")

        tasks = membership(row for row in tables["steps"] if row["id"].startswith("I_"))
        summaries = membership(row for row in tables["tests"] if row["group"] == "Infrastructure checks")
        if tasks != summaries:
            raise ValueError("Infrastructure summaries do not match the tasks for each edition")

    for name in tables:
        options = pages[name + ".html"].editions
        if [o.get("value") for o in options] != labels[::-1]:
            raise ValueError(f"Missing or misordered editions in {name}.html")
        for option in options:
            label = option["value"]
            if any(option.get("data-" + key) != str(n) for key, n in counts[label].items()):
                raise ValueError(f"Wrong catalogue totals for PTK {label} in {name}.html")

    # Earlier offline readers have release pages only for versions without a manual.
    baseline = pages.get("before-1.0.0.html")
    complete = baseline is not None
    if complete:
        if not {"changes", "bugs"} <= baseline.ids or ("a", "href", "index.html#coverage-baseline") not in baseline.links:
            raise ValueError("Incomplete baseline page in release history")
    elif any(f"release-{label}.html" in pages for version, label in zip(versions, labels) if version not in _RELEASE_PAGES):
        raise ValueError("Missing baseline page in release history")
    for version, label in zip(versions, labels):
        if complete:
            detail = f"release-{label}.html"
            required = {"releases", notes[version], "changes", "bugs", "coverage", "installation"}
            if detail not in pages or not required <= pages[detail].ids:
                raise ValueError(f"Missing release details for PTK {label}")
            pages[detail].check_catalogues(label, counts[label])
        if version in _RELEASE_PAGES:
            target = _RELEASE_PAGES[version]
            if target not in pages or not {"releases", notes[version]} <= pages[target].ids:
                raise ValueError(f"Missing release overview or anchor for PTK {label}")
            pages[target].check_catalogues(label, counts[label])
        else:
            for target in (f"{label}.html", f"api-{label}.html"):
                if target not in pages:
                    raise ValueError(f"Missing manual or API for PTK {label}")
                pages[target].check_catalogues(label, counts[label])


def verify(root: Path) -> dict:
    """Check file hashes, HTML navigation, chapters, release history and catalogue data."""
    return _verify(root, None)


def verification_batch():
    """Retain parsed HTML from the previous verified archive in this batch alone."""
    previous = {}

    def check(root):
        return _verify(root, previous)

    return check


def _verify(root: Path, previous) -> dict:
    files = _files(Path(root))
    versions = {}
    for name in files:
        if match := _VERSION.fullmatch(name):
            version = tuple(map(int, match.groups()))
            if name != ".".join(map(str, version)) + ".html":
                raise ValueError(f"Noncanonical manual filename: {name}")
            versions[version] = name
    labels = _release_labels(_HISTORY.union(versions))
    # Reuse only parsing. Each archive still needs a fresh manifest check,
    # link and script resolution, chapter checks and catalogue reconciliation.
    pages = {}
    current = {}
    for name, content in files.items():
        if not name.endswith(".html"):
            continue
        page = previous.get((name, content)) if previous is not None else None
        if page is None or page.release_labels != labels:
            page = _Page(name, content, labels)
        pages[name] = page
        if previous is not None:
            current[name, content] = page
    newest = versions[max(versions)]
    if max(versions) >= (1, 29, 7) and "install_ptk.py" not in files:
        raise ValueError("Missing public installation tool")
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
    tables = {}
    for name, (minimum, field) in _TABLES.items():
        filename = name + ".js"

        if filename not in pages[name + ".html"].scripts:
            raise ValueError(f"Missing script reference to {filename}")
        tables[name] = _rows(files[filename], name, minimum, field)
        report[name] = len(tables[name])
    if max(versions) >= (1, 29, 6):
        _check_editions(pages, notes, tables, report)
    if previous is not None:
        previous.clear()
        previous.update(current)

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
    print("Verified {files} files and {versions} manuals, {steps} tasks and {tests} checks. "
          "Latest PTK version {latest}.".format(**report))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

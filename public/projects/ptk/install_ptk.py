"""Reproduce the published PTK tutorial or prepare and install an offline wheel bundle.

Use a trusted copy of this script and the matching HTML manual. Run with
python -I install_ptk.py --help. Only check and bundle require network access.
"""

import argparse
from email.parser import BytesParser
from hashlib import file_digest, sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import sysconfig
from tempfile import TemporaryDirectory
from zipfile import BadZipFile, ZipFile


PROJECT = "python-to-kubernetes-framework"
PROFILES = ("core", "arrays", "galaxy-data", "keras-models", "torch-models", "telemetry")
SCHEMA = "ptk-wheelhouse/v1"
MANIFEST = "manifest.json"
TUTORIAL = ("ptk init hello", "ptk check hello/tasks.py", "ptk run hello/tasks.py",
            "ptk plan hello/tasks.py --fixture")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def target():
    """Match the native wheel platform, Python implementation, minor version and ABI."""
    return dict(platform=sysconfig.get_platform(), python=sys.implementation.cache_tag,
                abi=sysconfig.get_config_var("SOABI"))


def package(version, profile):
    require(isinstance(version, str) and re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version),
            "Use a numbered PTK release")
    require(profile in PROFILES, "Unknown dependency profile")
    return PROJECT + ("" if profile == "core" else f"[{profile}]") + "==" + version


def _block(page, start, end):
    """Keep a missing closing tag from borrowing a pin from the next release."""
    body, closed, _ = page.partition(start)[2].partition(end)
    require(page.count(start) == 1 and closed and "<section " not in body,
            "Missing or ambiguous installation information in the manual")
    return body


def _pin(section, start='<code class="wheel-hash">'):
    digest = _block(section, start, "</code>")
    require(re.fullmatch("[a-f0-9]{64}", digest), "Invalid release wheel checksum in the manual")
    return digest


def manual(directory, version):
    """Match the fixed example and wheel pin. Never execute commands parsed from HTML."""
    command = "python -m pip install " + package(version, "core") + "\n"
    page = (directory / (version + ".html")).read_text(encoding="utf-8")
    first = '<section id="first-steps">'
    example = _block(page, first, "</section>") if first in page else page
    require(_block(page, "<title>", "</title>") == f"Python to Kubernetes · PTK {version}"
            and command in example and "\n".join(TUTORIAL) + "\n" in example,
            "The public manual and installation example disagree")
    anchor = "what-changed-in-" + version.replace(".", "")
    section = _block(page, f'<section id="{anchor}">', "</section>")
    name = f"release-{version}.html"
    if 'class="release-link"' in section:
        require(section.count('class="release-link"') == 1 and f'<a class="release-link" href="{name}">' in section
                and "wheel-hash" not in section, "The release link and manual disagree")
        pin = None
    else:
        # Older editions put the installation instructions inside the release note.
        pin = _pin(section)
    if pin is None or "Published wheel SHA-256" in page:
        footer = _block(page, "<footer>", "</footer>")
        published = _pin(footer, "<p>Published wheel SHA-256 <code>")
        require(footer.count("Published wheel SHA-256") == 1 and footer.count('href="https://pypi.org/project/') == 1
                and f'<a href="https://pypi.org/project/{PROJECT}/{version}/">PyPI {version}</a>' in footer
                and pin in (None, published), "The wheel checksum and manual edition disagree")
        pin = published

    # A standalone manual is sufficient. If the reader includes the details, verify both copies.
    detail = directory / name
    if detail.exists():
        release = detail.read_text(encoding="utf-8")
        install = _block(release, '<section id="installation">', "</section>")
        require(_block(release, "<title>", "</title>").endswith(f" · PTK {version}")
                and command in install and _pin(install) == pin, "The release page and manual disagree")
    return pin


def run(command, cwd, *, online=False):
    """Avoid inherited pip settings, user imports, project credentials and previous pip caches."""
    keep = {"PATH", "SYSTEMROOT", "WINDIR", "TEMP", "TMP", "TMPDIR", "LANG", "LC_ALL"}
    if online:
        keep.update({"HTTP_PROXY", "HTTPS_PROXY", "NO_PROXY", "SSL_CERT_FILE", "REQUESTS_CA_BUNDLE"})
    env = {k: v for k, v in os.environ.items() if k.upper() in keep}
    env.update(HOME=str(cwd), USERPROFILE=str(cwd), PIP_CONFIG_FILE=os.devnull)
    result = subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            text=True, timeout=3600 if online else 1200, check=True)
    return result.stdout.strip()


def environment(folder, work):
    require(not folder.is_symlink() and not folder.exists(), "Use a new virtual environment directory")
    run([sys.executable, "-I", "-m", "venv", folder], work)
    return folder / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def pip(python, work, *args, online=False):
    return run([python, "-I", "-m", "pip", "--disable-pip-version-check", "--no-cache-dir",
                "--no-input", *args], work, online=online)


def tutorial(python, work, version):
    """Exercise the actual CLI entry point and verify that the fixture only made a plan."""
    cli = python.with_name("ptk.exe" if os.name == "nt" else "ptk")
    require(run([cli, "--version"], work) == version, "Installed PTK version differs from the manual")
    require("ptk init hello" in run([cli, "manual", "first-steps"], work), "Missing installed example")
    init, check, execute, plan = ([cli, *line.split()[1:]] for line in TUTORIAL)
    run(init, work)
    require("read.result -> double.value" in run(check, work), "Unexpected task graph")
    require(run(execute, work) == "8", "Unexpected task result")
    require("Infrastructure created: false" in run(plan, work), "Expected an offline preview")
    record = json.loads(run([*plan, "--json"], work))
    require(record["fixture_only"] is True and record["provider_contacted"] is False
            and record["infrastructure_created"] is False, "Unexpected provider activity")


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def regular(path):
    require(path.is_file() and not path.is_symlink(), "Use regular, local bundle files")


def inventory(root):
    """Only accept local wheels under plain filenames. Reject unexpected files and links."""
    require(root.is_dir() and not root.is_symlink(), "Expected an ordinary bundle directory")
    hashes = {}
    for path in sorted(root.iterdir()):
        regular(path)
        if path.name != MANIFEST:
            require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._+!-]*\.whl", path.name),
                    "Unexpected bundle file")
            hashes[path.name] = digest(path)
    return hashes


def requirements(root, files, version, profile, pin):
    """Build hash-locked requirements from inspected wheels, without accepting user pip options."""
    spec = package(version, profile)
    wheel = f"python_to_kubernetes_framework-{version}-py3-none-any.whl"
    require(wheel in files and files[wheel] == pin, "PTK wheel differs from the manual")
    packages = {}
    for filename, hash_value in files.items():
        with ZipFile(root / filename) as archive:
            records = [name for name in archive.namelist() if name.endswith(".dist-info/METADATA")]
            require(len(records) == 1 and archive.getinfo(records[0]).file_size < 8 << 20,
                    "Expected a single wheel metadata record")
            metadata = BytesParser().parsebytes(archive.read(records[0]))
        name, release = metadata.get("Name", ""), metadata.get("Version", "")
        require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", name)
                and re.fullmatch(r"[0-9][a-zA-Z0-9._+!-]*", release), "Unexpected distribution name or version")
        key = re.sub(r"[-_.]+", "-", name).lower()
        require(key not in packages and (key == PROJECT) == (filename == wheel), "Duplicate or mislabeled package")
        require(all("@" not in item for item in metadata.get_all("Requires-Dist", [])),
                "Direct dependency URLs are not permitted offline")
        if key == PROJECT:
            require(release == version and (profile == "core" or profile in metadata.get_all("Provides-Extra", [])),
                    "PTK metadata differs from the requested version or profile")
        package_spec = spec if key == PROJECT else f"{name}=={release}"
        packages[key] = f"{package_spec} --hash=sha256:{hash_value}\n"
    return "".join(packages.values())


def verify(root, expected):
    manifest = root / MANIFEST
    regular(manifest)
    require(manifest.stat().st_size <= 1 << 20, "Oversized manifest")
    raw = manifest.read_bytes()
    require(sha256(raw).hexdigest() == expected, "Manifest differs from the independently saved SHA-256")
    data = json.loads(raw)
    require(data["schema"] == SCHEMA and data["target"] == target(), "Incompatible bundle format or target")
    require(inventory(root) == data["wheels"], "Bundle file or checksum mismatch")
    lock = requirements(root, data["wheels"], data["version"], data["profile"], data["ptk_sha256"])
    return data, lock


def install(root, expected, destination=None):
    """Verify before creating the destination, then repeat hash validation inside pip."""
    if destination is not None:
        require(not destination.resolve().is_relative_to(root.resolve()), "Keep the environment outside the bundle")
    data, lock = verify(root, expected)
    with TemporaryDirectory(prefix="ptk-test-") as temp:
        work = Path(temp).resolve()
        python = environment(destination if destination is not None else work / "venv", work)
        (work / "requirements.txt").write_text(lock, encoding="ascii")
        pip(python, work, "install", "--no-index", "--only-binary=:all:", "--require-hashes",
            "--find-links", root.as_uri(), "-r", "requirements.txt")
        pip(python, work, "check")
        tutorial(python, work, data["version"])
    return dict(version=data["version"], profile=data["profile"], target=data["target"],
                wheel_count=len(data["wheels"]), ptk_sha256=data["ptk_sha256"],
                manifest_sha256=expected, tutorial_result=8, provider_contacted=False)


def prepare(directory, version, profile, destination=None):
    pin = manual(directory, version)
    spec = package(version, profile)
    if destination is not None:
        require(not destination.is_symlink() and not destination.exists(), "Use a new bundle directory")
    with TemporaryDirectory(prefix="ptk-download-", dir=destination.parent if destination else None) as temp:
        work = Path(temp).resolve()
        python = environment(work / "resolver", work)
        root = work / "wheels"
        root.mkdir()
        pip(python, work, "download", "--index-url", "https://pypi.org/simple", "--only-binary=:all:",
            "--dest", root, spec, online=True)
        data = dict(schema=SCHEMA, version=version, profile=profile, target=target(),
                    ptk_sha256=pin, wheels=inventory(root))
        raw = (json.dumps(data, sort_keys=True, indent=2) + "\n").encode("ascii")
        (root / MANIFEST).write_bytes(raw)
        result = install(root, sha256(raw).hexdigest())
        if destination is not None:
            root.rename(destination)
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for name, description in (("check", "Reproduce the public example using only PyPI wheels"),
                              ("bundle", "Keep a tested native wheelhouse for offline use")):
        command = sub.add_parser(name, help=description)
        command.add_argument("version")
        command.add_argument("--manual-directory", type=Path, default=Path(__file__).resolve().parent)
        command.add_argument("--profile", choices=PROFILES, default="core")
        if name == "bundle":
            command.add_argument("bundle", type=Path)
    command = sub.add_parser("install", help="Install an independently pinned bundle offline and test it")
    command.add_argument("bundle", type=Path)
    command.add_argument("environment", type=Path)
    command.add_argument("--sha256", required=True, help="trusted manifest_sha256 from bundle creation")
    args = parser.parse_args()
    try:
        if args.action == "install":
            result = install(args.bundle.absolute(), args.sha256, args.environment.absolute())
        else:
            destination = args.bundle.absolute() if args.action == "bundle" else None
            result = prepare(args.manual_directory, args.version, args.profile, destination)
        print(json.dumps(result, sort_keys=True, indent=2))
    except (OSError, ValueError, TypeError, KeyError, BadZipFile, subprocess.SubprocessError) as error:
        parser.exit(1, f"PTK installation check failed. {error}\n")


if __name__ == "__main__":
    main()

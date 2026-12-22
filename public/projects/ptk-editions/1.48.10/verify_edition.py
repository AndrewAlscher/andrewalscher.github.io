"""Verify a PTK edition offline with Python 3.12+, OpenSSL 3 and a separately trusted key fingerprint."""

import argparse
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def read(path, limit=64 << 10):
    require(path.is_file() and not path.is_symlink() and path.stat().st_size <= limit,
            f"Missing, linked or oversized file {path.name}")
    return path.read_bytes()


def manifest(hashes):
    return "".join(f"{value}  {name}\n" for name, value in sorted(hashes.items())).encode("ascii")


def verify(directory, version, fingerprint, *, distributions=None, snapshot=None):
    """Treat all downloaded names and metadata as untrusted until the signature and inventory match."""
    require(re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", version), "Invalid version")
    key = read(directory / "release.der", 44)
    require(len(key) == 44 and key.startswith(bytes.fromhex("302a300506032b6570032100"))
            and digest(key) == fingerprint, "Unexpected Ed25519 public key")
    message = read(directory / "receipt.json")
    signature = read(directory / "receipt.sig", 64)
    with TemporaryDirectory() as work:
        root = Path(work)
        for name, data in (("message", message), ("key", key), ("sig", signature)):
            (root / name).write_bytes(data)
        result = subprocess.run(
            ["openssl", "pkeyutl", "-verify", "-pubin", "-keyform", "DER", "-inkey", root / "key",
             "-rawin", "-in", root / "message", "-sigfile", root / "sig"],
            timeout=15, stdin=subprocess.DEVNULL, capture_output=True)
        require(result.returncode == 0, "Invalid release signature")
    receipt = json.loads(message)
    require(json.dumps(receipt, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("ascii") == message
            and set(receipt) == {"schema", "project", "version", "issued", "key_sha256", "sha256", "verifier_sha256",
                                "index_sha256"}
            and receipt["schema"] == "ptk-public-edition/v1" and receipt["project"] == "python-to-kubernetes-framework"
            and receipt["version"] == version and receipt["key_sha256"] == fingerprint
            and date.fromisoformat(receipt["issued"]).isoformat() == receipt["issued"], "Incorrect release receipt")
    stem = f"python_to_kubernetes_framework-{version}"
    archives = (stem + "-py3-none-any.whl", stem + ".tar.gz")
    manuals = (f"ptk-{version}.pdf", f"ptk-{version}.zip")
    hashes = receipt["sha256"]
    require(set(hashes) == set(archives + manuals)
            and all(re.fullmatch("[0-9a-f]{64}", value) for value in hashes.values())
            and manifest(hashes) == read(directory / "SHA256SUMS"), "Wrong checksums or archive names")
    identity = digest(manifest({name: hashes[name] for name in manuals}))
    require(snapshot is None or snapshot == identity, "Different documentation snapshot")
    require(digest(read(directory / "verify_edition.py")) == receipt["verifier_sha256"], "Verifier changed")
    require(digest(read(directory / "index.html")) == receipt["index_sha256"], "Edition page changed")
    for folder, names in ((directory / identity, manuals), (distributions, archives)):
        if folder is not None:
            require(not folder.is_symlink(), "Unexpected directory link")
            for name in names:
                require(digest(read(folder / name, 64 << 20)) == hashes[name], f"Checksum mismatch for {name}")
    return dict(version=version, issued=receipt["issued"], snapshot_sha256=identity,
                receipt_sha256=digest(message), key_sha256=fingerprint,
                distributions_checked=distributions is not None)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("version")
    parser.add_argument("--key-sha256", required=True, help="trusted SHA-256 of the DER release key")
    parser.add_argument("--snapshot", help="expected documentation identity from a citation")
    parser.add_argument("--directory", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--distributions", type=Path, help="directory with the PyPI wheel and source archive")
    args = parser.parse_args()
    try:
        result = verify(args.directory, args.version, args.key_sha256,
                        distributions=args.distributions, snapshot=args.snapshot)
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError) as error:
        print(f"Edition verification failed. {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

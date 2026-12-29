"""Deterministic provisional payload. Commit and approval live in the outer record."""

import hashlib
import json
from pathlib import Path

from .document import Finding, check, require

BASE = "scripts/headless_profile/"
CLI = "scripts/validate-headless-profile.py"
EXAMPLES = (
    "durable",
    "durable-inventory",
    "read-only",
    "read-only-inventory",
    "malformed-input",
    "unknown-role",
    "unmapped-route",
    "wrong-version",
)
SCHEMAS = ("inventory", "declaration", "components", "compatibility", "report", "recovery")
SOURCES = (
    "authority",
    "bindings",
    "document",
    "disclosure",
    "equivalence",
    "package",
    "validation",
)
MEMBERS = {
    **{name + ".py": "validator" for name in SOURCES},
    **{"data/" + name + ".schema.json": "schema" for name in SCHEMAS},
    **{"data/examples/" + name + ".json": "fixture" for name in EXAMPLES},
    "evaluate.py": "interpreter",
    "evaluate.mjs": "interpreter",
    "data/cases.json": "cases",
    "data/authority.json": "vectors",
    "data/tracking.json": "table",
    "data/worker.json": "table",
    "data/tracking-vectors.json": "vectors",
    "data/worker-vectors.json": "vectors",
}


# Active components are individually listed. No wildcard adds a new executable.
ACTIVE = {
    "driver.py": "driver",
    "provider_double.py": "double",
    "receipts.py": "validator",
    "pins.py": "validator",
    "pack.py": "validator",
    "suite.py": "driver",
    **{
        "cases/" + name + ".py": "driver"
        for name in (
            "access",
            "schedule",
            "admission",
            "takeover",
            "restore",
            "evidence",
            "ingress",
            "versions",
            "retirement",
        )
    },
}
MEMBERS.update(ACTIVE)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def build(root):
    root = Path(root).resolve()
    directory = root / BASE
    require(not (root / "scripts").is_symlink() and not directory.is_symlink(), "unsafe-root")
    found = set()
    for p in directory.rglob("*"):
        require(not p.is_symlink(), "unsafe-link")
        if p.is_dir():
            continue
        if p.parent.name == "__pycache__" and p.suffix == ".pyc":
            continue
        found.add(p.relative_to(directory).as_posix())
    require(found == MEMBERS.keys(), "membership")
    artifacts = {BASE + k: v for k, v in MEMBERS.items()} | {CLI: "validator"}
    files = []
    for path, kind in sorted(artifacts.items()):
        member = root / path
        require(not member.is_symlink() and member.is_file(), "unsafe-member")
        files.append(dict(path=path, artifact=kind, sha256=digest(member.read_bytes())))
    interfaces = [
        dict(
            name="validator",
            inputs=["declaration", "inventory"],
            outputs=["offline-verdict"],
            vectors=["authority.json", "examples"],
        )
    ]
    for table in ("tracking", "worker"):
        interfaces.append(
            dict(
                name=table,
                inputs=["table", "edition", "digest", "state", "policy"],
                outputs=["decision", "reason", "delay", "effects", "table", "edition", "digest"],
                vectors=[table + "-vectors.json"],
            )
        )
    manifest = dict(
        schema_version=1,
        kind="components",
        edition=1,
        versions=["1.0.0"],
        withdrawal_source="release-record",
        files=files,
        interfaces=interfaces,
    )
    check("components", manifest)
    return (json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify(root, approved_digest, version, withdrawn):
    """The verifier's caller supplies the independently trusted pin and withdrawal set."""
    require(isinstance(withdrawn, (set, frozenset)), "withdrawal-record")
    raw = build(root)
    require(digest(raw) == approved_digest, "substitution")
    require(approved_digest not in withdrawn, "withdrawn-manifest")
    manifest = json.loads(raw)
    require(version in manifest["versions"], "incompatible")
    for row in manifest["files"]:
        if row["sha256"] in withdrawn:
            raise Finding("withdrawn " + row["path"])
    return raw

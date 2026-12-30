"""Deterministic provisional payload. Commit and approval live in the outer record."""

import hashlib
import json
from pathlib import Path

from .document import Finding, check, require

if __package__ == "headless_profile":
    from factory_components import MOUNTS
else:
    from ..factory_components import MOUNTS

# Closed inventory of the imported packages, including eager __init__ dependencies.
# Selection stays in the gitlinks. The job can withdraw an individual source digest.
RUNTIME = {
    "openxmuscle": (
        "execution.py", "managed.py", "independent.py", "worker.py",
        "provider_double.py", "evaluate.py", "data/worker.json",
    ),
    "openxmesh": (
        "bindings.py", "catalog.py", "disclosure.py", "document.py",
        "messages.py", "router.py", "data/inventory.schema.json", "data/declaration.schema.json",
    ),
    "openxmind": (
        "planner.py", "council.py", "tracking.py", "data/tracking.json",
    ),
}
LOADER = "scripts/factory_components.py"


def runtime_files():
    return {
        f"{MOUNTS[name][0]}/code/src/{name}/{path}": name
        for name, paths in RUNTIME.items() for path in ("__init__.py", *paths)
    }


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


def check_membership(root):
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


def build(root):
    root = Path(root).resolve()
    check_membership(root)
    artifacts = {BASE + k: v for k, v in MEMBERS.items()} | {CLI: "validator"}
    artifacts[LOADER] = "validator"
    for name in runtime_files():
        if name.endswith(".schema.json"):
            artifacts[name] = "schema"
        else:
            artifacts[name] = "table" if name.endswith(".json") else "validator"
    files = []
    for path, kind in sorted(artifacts.items()):
        member = root / path
        require(member.resolve() == member and member.is_file(), "unsafe-member")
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

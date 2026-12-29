"""Trusted job-side resolver. The domain never supplies the approval or withdrawal set."""

import hashlib
import json
from pathlib import Path
import re

from .document import require
from .package import BASE, MEMBERS, CLI, LOADER, runtime_files

if __package__ == "headless_profile":
    from factory_components import code_root, git
else:
    from ..factory_components import code_root, git

# Only the approved pre-component package has the previous inventory.
# Its trusted caller still supplies both the commit and the review digest.
ORIGINAL_PILOT = "f43628df32c2f264da7cc4d250a977f423cb040583caff656d8029503fda5b62"

SCRIPTS = (
    "scripts/check-headless-architecture.py",
    "scripts/validate-headless-evidence.py",
    "scripts/apply-domain-starter.py",
)
HARNESS = "tests/headless_profile/harness.py"
FIXTURE = "tests/headless_profile/fixtures/isolated/"
FIXTURE_FILES = ("flat.json", "nested.json", "duplicate.json", "catalog.json", "target.py")
TEMPLATES = (
    "templates/headless-profile/profile.md",
    "templates/headless-profile/target.example.json",
)


def hash_manifest(manifest):
    return hashlib.sha256(
        json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def manifest(root, *, approved_digest=None):
    root = Path(root).resolve()
    files = {BASE + name for name in MEMBERS} | {CLI, HARNESS, *SCRIPTS, *TEMPLATES}
    if approved_digest != ORIGINAL_PILOT:
        files.add(LOADER)
        files.update(runtime_files())
    files.update(FIXTURE + name for name in FIXTURE_FILES)
    for name in (BASE, FIXTURE, "templates/headless-profile/"):
        directory = root / name
        for item in directory.rglob("*"):
            require(not item.is_symlink(), "linked-input")
            if not item.is_dir() and not (
                item.parent.name == "__pycache__" and item.suffix == ".pyc"
            ):
                require(item.relative_to(root).as_posix() in files, "unlisted-member")
    result = {}
    for name in sorted(files):
        path = root / name
        require(path.resolve() == path and path.is_file(), "missing-or-linked-component")
        result[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def git_files(root, commit, files):
    root = Path(root).resolve()
    require(
        re.fullmatch("[0-9a-f]{40}", commit)
        and git(root, "rev-parse", "HEAD").decode().strip() == commit,
        "wrong-checkout",
    )
    components = runtime_files()
    local = {k: v for k, v in files.items() if k not in components}
    verify_tree(root, commit, local)
    for name in sorted({components[k] for k in files if k in components}):
        code = code_root(name, root)
        selected = {
            (root / k).relative_to(code).as_posix(): v for k, v in files.items()
            if components.get(k) == name
        }
        verify_tree(code, "HEAD", selected)


def verify_tree(root, commit, files):
    rows = git(root, "ls-tree", "-r", commit, "--", *files).decode().splitlines()
    require(len(rows) == len(files), "missing-pinned-file")
    for line in rows:
        fields, path = line.split("\t", 1)
        require(fields.split()[0] in ("100644", "100755") and path in files, "untrusted-member")
        require(
            hashlib.sha256(git(root, "show", commit + ":" + path)).hexdigest() == files[path],
            "substitution " + path,
        )


def resolve(declaration, required, approved, withdrawn, root=None):
    if declaration is None:
        require(required is False, "missing-declaration")
        return None
    require(
        isinstance(approved, dict) and approved.get("owner") and root is not None,
        "missing-approval",
    )
    require(isinstance(withdrawn, (set, frozenset)), "missing-withdrawals")
    require(declaration.get("source") == approved.get("mode") == "pilot", "wrong-edition")
    pin = declaration.get("pilot")
    require(
        isinstance(pin, dict)
        and all(pin.get(k) == approved.get(k) for k in ("commit", "manifest")),
        "wrong-pilot",
    )
    release = declaration.get("release", {}).get("commit")
    require(release == approved.get("release") and release != pin["commit"], "release-pin")
    release_data = declaration["release"]
    require(
        all(
            release_data.get(k) and release_data[k] == approved.get("release_" + k)
            for k in ("manifest", "tag")
        ),
        "release-identity",
    )
    require(release_data["manifest"] not in withdrawn, "withdrawn-release")
    files = manifest(root, approved_digest=approved.get("manifest"))
    require(hash_manifest(files) == pin["manifest"], "substitution")
    require(not ({pin["manifest"], *files.values()} & withdrawn), "withdrawn-component")
    git_files(root, pin["commit"], files)
    return pin["commit"]

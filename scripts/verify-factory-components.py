#!/usr/bin/env python3
"""Check only the selected public component assemblies and their own dependencies."""

from __future__ import annotations

import hashlib
from pathlib import Path
import re
import subprocess
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
DIRECT = ("openXmuscle", "openXmesh", "openXmind",)
FOUNDRY = "openXfoundry"
MUSCLE = "openXmuscle"
ROLES = ("spec", "code")


class PinRefusal(ValueError):
    """A component selection failed admission."""


def require(value, message):
    if not value:
        raise PinRefusal(message)


def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args])


def tree_digest(repo, revision):
    """Hash sorted, unquoted tree entries with the openRepoShape newline rule."""
    entries = git(repo, "ls-tree", "-rz", revision).split(b"\0")
    return hashlib.sha256(b"".join(row + b"\n" for row in sorted(entries) if row)).hexdigest()


def gitlinks(repo, *, staged=False):
    args = ("ls-files", "-s", "-z") if staged else ("ls-tree", "-rz", "HEAD")
    entries = {}
    for row in git(repo, *args).split(b"\0"):
        if not row.startswith(b"160000 "):
            continue
        meta, path = row.decode().split("\t", 1)
        _, second, third = meta.split()
        require(not staged or third == "0", f"{path} has unresolved stages")
        entries[path] = second if staged else third
    return entries


def verify_leaf(path):
    links = gitlinks(path)
    require(not links, f"{path} has unexpected dependency edges {sorted(links)}")


def guard_pin(pin):
    """Validate the whole-tree pin without consulting a checkout."""
    require(type(pin.get("schema_version")) is int and pin["schema_version"] == 1,
            "unexpected schema_version")
    require(pin.get("kind") == "pinned_contract_manifest", "unexpected kind")
    source = pin.get("source_repository")
    names = {f"opensoft/{name}": name for name in (*DIRECT, FOUNDRY)}
    require(isinstance(source, str) and source in names, "unexpected source_repository")
    name = names[source]
    require(pin.get("submodule_path") == f"components/{name}", "unexpected submodule_path")
    require(pin.get("revision_kind") == "commit", "unexpected revision_kind")
    commit = pin.get("commit")
    require(isinstance(commit, str) and re.fullmatch("[0-9a-f]{40}", commit), "invalid commit")
    require(pin.get("digest_algorithm") == "sha256", "unexpected digest_algorithm")
    require(pin.get("digest_definition") == "sorted-ls-tree-r-v1", "unexpected digest_definition")
    digests = pin.get("digests")
    digest = digests.get("tree_sha256") if isinstance(digests, dict) else None
    require(isinstance(digest, str) and re.fullmatch("[0-9a-f]{64}", digest),
            "invalid digests.tree_sha256")
    require("files" not in pin, "unexpected files in whole-tree pin")
    return name


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep=deep)
        require(len(mapping) == len(node.value), "duplicate key in component metadata")
        return mapping


def document(path):
    require(path.is_file() and not path.is_symlink(), f"Missing regular file {path}")
    data = yaml.load(path.read_bytes(), Loader=UniqueLoader)
    require(isinstance(data, dict), f"Expected a mapping in {path}")
    return data


def read_pin(path, name):
    pin = document(path)
    try:
        require(guard_pin(pin) == name, f"expected source_repository opensoft/{name}")
    except PinRefusal as exc:
        raise PinRefusal(f"{path}: {exc}") from exc
    return pin


def verify_content(repo, commit, pin):
    require(repo.resolve() == repo and (repo / ".git").exists(),
            f"Initialize {repo} with git submodule update --init --recursive -- components")
    require(Path(git(repo, "rev-parse", "--show-toplevel").decode().strip()).resolve() == repo,
            f"{repo} is not an independent checkout")
    require(pin.get("commit") == commit == git(repo, "rev-parse", "HEAD").decode().strip(),
            f"{repo} pin, gitlink and checkout commit must agree")
    require(pin["digests"]["tree_sha256"] == tree_digest(repo, commit),
            f"{repo} tree digest mismatch")
    require(not git(repo, "status", "--porcelain", "--ignore-submodules=none"),
            f"{repo} has uncommitted changes")


RETAINED = {
    "openXwallet": "openXwallet",
    "openXdox": "openXdox",
    "openDox": "openDox",
    "installs/omnigent-install": "Omnigent-Install",
}


def remove_retained_mount(fields, mount, name):
    """Preserve original mount identities. Their existing gates own revision policy."""
    prefix = f"submodule.{mount}."
    own = [field[len(prefix):] for field in fields if field.startswith(prefix)]
    expected = [f"path\n{mount}"]
    if mount == "installs/omnigent-install" and "branch\nmain" in own:
        expected.append("branch\nmain")
    origins = ("git@github.com:opensoft/", "https://github.com/opensoft/")
    allowed = [sorted([*expected, f"url\n{origin}{name}{suffix}"])
               for origin in origins for suffix in (".git", "")]
    require(sorted(own) in allowed, f"Unexpected path, URL or selector for {mount}")
    return [field for field in fields if not field.startswith(prefix)]


def verify_edges(repo, expected, *, parent=False):
    links = gitlinks(repo, staged=parent)
    raw = git(repo, "config", "--no-includes", "--file", ".gitmodules", "-z", "--list")
    fields = raw.decode().rstrip("\0").split("\0")
    if parent:
        for mount, name in RETAINED.items():
            require(mount in links, f"Missing retained submodule in parent mounts: {mount}")
            del links[mount]
            fields = remove_retained_mount(fields, mount, name)
    require(links.keys() == expected.keys(), f"{repo} has unexpected or missing component mounts")
    wanted = []
    for path, name in expected.items():
        wanted.extend([f"submodule.{path}.path\n{path}",
                       f"submodule.{path}.url\nhttps://github.com/opensoft/{name}.git"])
    require(sorted(fields) == sorted(wanted), f"{repo} has unexpected component URLs or selectors")
    return links


MOUNT_PREFIX = "components/"


def verify_assembly(parent, name, revision):
    base = parent / "components" / name
    pin = read_pin(parent / "contracts" / f"{name.lower()}-pin.yaml", name)
    verify_content(base, revision, pin)
    manifest = document(base / "project.yaml")
    require(manifest["id"] == name.lower() and manifest["visibility"] == "public",
            f"{name} must be the declared public assembly")
    products = [FOUNDRY] if name == MUSCLE else []
    require(manifest["neutral_product_pins"] == products, f"{name} has unexpected dependencies")
    expected = {role: f"{name}-{role}" for role in ROLES}
    expected.update({MOUNT_PREFIX + product: product for product in products})
    links = verify_edges(base, expected)
    for role in ROLES:
        leaf = base / role
        role_pin = document(base / "contracts" / f"{role}-pin.yaml")
        require(role_pin["source_repository"] == f"opensoft/{name}-{role}",
                f"{name} has a foreign {role} leg")
        verify_content(leaf, links[role], role_pin)
        verify_leaf(leaf)
    for product in products:
        verify_assembly(base, product, links[MOUNT_PREFIX + product])


def validate_selected(base, name):
    # Never run the child scripts until the whole selected tree has passed.
    validators = ["validate-manifest.py", "validate-pins.py"]
    if name == MUSCLE:
        validators[-1] = "validate-foundry.py"
    for validator in validators:
        subprocess.run([sys.executable, "-B", "scripts/" + validator], cwd=base, check=True)


def main():
    for name in (MUSCLE, "openXmesh", "openXmind", FOUNDRY):
        path = ROOT / "contracts" / f"{name.lower()}-pin.yaml"
        require((name in DIRECT) == path.exists(), f"Missing or unexpected selection {path}")
    expected = {MOUNT_PREFIX + name: name for name in DIRECT}
    links = verify_edges(ROOT, expected, parent=True)
    for path, name in expected.items():
        verify_assembly(ROOT, name, links[path])
    for path, name in expected.items():
        validate_selected(ROOT / path, name)
        print(f"Verified {path} at {links[path]}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, TypeError, ValueError, yaml.YAMLError,
            subprocess.CalledProcessError) as exc:
        sys.exit(f"Component verification failed: {exc}")

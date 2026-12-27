"""Regression cases for the component admission graph, offline and synthetic."""

import hashlib
import importlib.util
from pathlib import Path
import subprocess

import pytest
import yaml

SCRIPT = Path(__file__).resolve().parents[2] / "scripts/verify-factory-components.py"
SPEC = importlib.util.spec_from_file_location("factory_components", SCRIPT)
check = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check)


def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args], text=True).strip()


def commit(root):
    git(root, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "-qm", "synthetic tree")
    return git(root, "rev-parse", "HEAD")


@pytest.fixture
def leaf(tmp_path):
    root = tmp_path / "code"
    root.mkdir()
    git(root, "init", "-q")
    (root / "source").write_text("fixture\n")
    git(root, "add", "source")
    commit(root)
    return root


def test_clean_leaf_and_independent_digest(leaf):
    check.verify_leaf(leaf)
    row = git(leaf, "ls-tree", "-r", "HEAD")
    expected = hashlib.sha256((row + "\n").encode()).hexdigest()
    assert check.tree_digest(leaf, "HEAD") == expected


def test_clean_repinned_leg_cannot_mount_a_foreign_component(leaf):
    old = git(leaf, "rev-parse", "HEAD")
    path = "components/openXfoundry"
    git(leaf, "update-index", "--add", "--cacheinfo", f"160000,{old},{path}")
    new = commit(leaf)
    (leaf / path).mkdir(parents=True)
    assert not git(leaf, "status", "--porcelain", "--ignore-submodules=none")
    # A correct new pin alone cannot prove this leg is a leaf.
    pin = {"commit": new, "digests": {"tree_sha256": check.tree_digest(leaf, new)}}
    check.verify_content(leaf, new, pin)
    with pytest.raises(ValueError, match="openXfoundry"):
        check.verify_leaf(leaf)


def test_inconsistent_pin(leaf):
    head = git(leaf, "rev-parse", "HEAD")
    with pytest.raises(ValueError, match="digest"):
        check.verify_content(leaf, head, {"commit": head, "digests": {"tree_sha256": "0" * 64}})
    with pytest.raises(ValueError, match="commit"):
        check.verify_content(leaf, head, {"commit": "main"})


def test_missing_checkout_refuses_even_with_sibling(leaf):
    path = leaf.parent / "components" / "code"
    path.mkdir(parents=True)
    with pytest.raises(ValueError, match="submodule update"):
        check.verify_content(path, git(leaf, "rev-parse", "HEAD"), {})


@pytest.mark.parametrize("key", ["schema_version", "source_repository", "revision_kind",
                                 "submodule_path", "commit", "digests", "files",
                                 "digest_definition", "kind", "digest_algorithm"])
def test_pin_metadata_cannot_redirect_selection(tmp_path, key):
    data = check.document(check.ROOT / "contracts/openxmuscle-pin.yaml")
    data[key] = "foreign"
    path = tmp_path / "selection.yaml"
    path.write_text(yaml.safe_dump(data))
    with pytest.raises(ValueError, match=key):
        check.read_pin(path, "openXmuscle")


def test_duplicate_key_fails_closed(tmp_path):
    path = tmp_path / "pin.yaml"
    path.write_text("commit: one\ncommit: two\n")
    with pytest.raises(ValueError, match="duplicate"):
        check.read_pin(path, "openXmuscle")


def test_foreign_url_rejected_even_with_valid_gitlink(leaf):
    git(leaf, "config", "-f", ".gitmodules", "submodule.spec.path", "spec")
    git(leaf, "config", "-f", ".gitmodules", "submodule.spec.url",
        "https://github.com/opensoft/openXfoundry-code.git")
    old = git(leaf, "rev-parse", "HEAD")
    git(leaf, "update-index", "--add", "--cacheinfo", f"160000,{old},spec")
    git(leaf, "add", ".gitmodules")
    commit(leaf)
    with pytest.raises(ValueError, match="URLs"):
        check.verify_edges(leaf, {"spec": "openXmuscle-spec"})


@pytest.fixture
def parent(leaf):
    # Use all four existing mount paths so this is a valid parent before the edit.
    mounts = {"openXwallet": "openXwallet", "openXdox": "openXdox", "openDox": "openDox",
              "installs/omnigent-install": "Omnigent-Install"}
    rev = git(leaf, "rev-parse", "HEAD")
    for path, project in mounts.items():
        git(leaf, "update-index", "--add", "--cacheinfo", f"160000,{rev},{path}")
        git(leaf, "config", "-f", ".gitmodules", f"submodule.{path}.path", path)
        git(leaf, "config", "-f", ".gitmodules", f"submodule.{path}.url",
            f"git@github.com:opensoft/{project}.git")
    check.verify_edges(leaf, {}, parent=True)
    return leaf


def test_duplicate_parent_selection_outside_components_rejected(parent):
    git(parent, "config", "-f", ".gitmodules", "submodule.other.path", "other")
    git(parent, "config", "-f", ".gitmodules", "submodule.other.url",
        "https://github.com/opensoft/openXfoundry.git")
    old = git(parent, "rev-parse", "HEAD")
    git(parent, "update-index", "--add", "--cacheinfo", f"160000,{old},other")
    with pytest.raises(ValueError, match="mounts"):
        check.verify_edges(parent, {}, parent=True)


@pytest.mark.parametrize("other", ["openXfoundry", "openXfoundry-code.git", "openXmesh-spec"])
def test_installer_must_retain_its_own_identity(parent, other):
    git(parent, "config", "-f", ".gitmodules", "submodule.installs/omnigent-install.url",
        "https://github.com/opensoft/" + other)
    with pytest.raises(ValueError, match="omnigent-install"):
        check.verify_edges(parent, {}, parent=True)

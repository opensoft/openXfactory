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
    revision = git(leaf, "rev-parse", "HEAD")
    with pytest.raises(ValueError, match="submodule update"):
        check.verify_content(path, revision, {})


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
    git(leaf, "config", "-f", ".gitmodules", "submodule.installs/omnigent-install.branch", "main")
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


def mount(repo, path, name, source):
    """Link a local Git fixture without fetching the advertised HTTPS remote."""
    child = repo / path
    child.mkdir(parents=True)
    git(child, "init", "-q")
    source(child, name)
    revision = commit(child)
    git(repo, "config", "-f", ".gitmodules", f"submodule.{path}.path", path)
    git(repo, "config", "-f", ".gitmodules", f"submodule.{path}.url",
        f"https://github.com/opensoft/{name}.git")
    git(repo, "update-index", "--add", "--cacheinfo", f"160000,{revision},{path}")
    pin = {
        "schema_version": 1, "kind": "pinned_contract_manifest",
        "source_repository": f"opensoft/{name}", "submodule_path": path,
        "commit": revision, "revision_kind": "commit", "digest_algorithm": "sha256",
        "digest_definition": "sorted-ls-tree-r-v1",
        "digests": {"tree_sha256": check.tree_digest(child, revision)},
    }
    key = path if path in ("code", "spec") else name.lower()
    contracts = repo / "contracts"
    contracts.mkdir(exist_ok=True)
    (contracts / f"{key}-pin.yaml").write_text(yaml.safe_dump(pin))


def write_leg(repo, name):
    (repo / "source").write_text(name)
    git(repo, "add", "--", "source")


def write_assembly(repo, name):
    products = ["openXfoundry"] if name == "openXmuscle" else []
    (repo / "project.yaml").write_text(yaml.safe_dump({
        "id": name.lower(), "visibility": "public", "neutral_product_pins": products,
    }))
    for role in ("spec", "code"):
        mount(repo, role, f"{name}-{role}", write_leg)
    for product in products:
        mount(repo, f"components/{product}", product, write_assembly)
    scripts = repo / "scripts"
    scripts.mkdir()
    for validator in ("manifest", "foundry" if products else "pins"):
        (scripts / f"validate-{validator}.py").write_text(f"print('{name} {validator}')\n")
    git(repo, "add", "--", ".gitmodules", "project.yaml", "contracts", "scripts")


@pytest.fixture
def stack(parent, monkeypatch):
    for project in check.DIRECT:
        mount(parent, f"components/{project}", project, write_assembly)
    monkeypatch.setattr(check, "ROOT", parent)
    return parent


def test_recursive_selection_runs_only_expected_validators(stack, capfd):
    check.main()
    output = capfd.readouterr().out.splitlines()
    for name in check.DIRECT:
        validator = "foundry" if name == "openXmuscle" else "pins"
        assert f"{name} manifest" in output
        assert f"{name} {validator}" in output
        selected = git(stack / "components" / name, "rev-parse", "HEAD")
        assert f"Verified components/{name} at {selected}" in output


def test_dirty_nested_leg_prevents_execution(stack, capfd):
    nested = stack / "components/openXmuscle/components/openXfoundry/code"
    (nested / "source").write_text("locally changed")
    with pytest.raises(check.PinRefusal, match="uncommitted changes"):
        check.main()
    assert capfd.readouterr().out == ""


def test_unexpected_parent_foundry_pin_prevents_execution(stack, capfd):
    (stack / "contracts/openxfoundry-pin.yaml").write_text("unexpected: true\n")
    with pytest.raises(check.PinRefusal, match="unexpected selection"):
        check.main()
    assert capfd.readouterr().out == ""


def test_validator_failure_stops_the_sequence(tmp_path, capfd):
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "validate-manifest.py").write_text("raise SystemExit(7)\n")
    (scripts / "validate-pins.py").write_text("print('unreachable')\n")
    with pytest.raises(subprocess.CalledProcessError) as error:
        check.validate_selected(tmp_path, "openXmesh")
    assert error.value.returncode == 7
    assert capfd.readouterr().out == ""

def test_runtime_follows_the_committed_assembly_chain(stack):
    from scripts.factory_components import code_root, ComponentError

    commit(stack)
    muscle = stack / "components/openXmuscle"
    foundry = muscle / "components/openXfoundry"
    code = foundry / "code"
    assert code_root("openxfoundry", stack) == code
    with pytest.raises(ComponentError, match="Unknown"):
        code_root("../openxfoundry", stack)
    (code / "source").write_text("staged drift")
    git(code, "add", "source")
    with pytest.raises(ComponentError, match="Uncommitted"):
        code_root("openxfoundry", stack)
    commit(code)
    with pytest.raises(ComponentError, match="gitlink for code"):
        code_root("openxfoundry", stack)
    git(foundry, "add", "code")
    commit(foundry)
    with pytest.raises(ComponentError, match="gitlink for components/openXfoundry"):
        code_root("openxfoundry", stack)
    git(muscle, "add", "components/openXfoundry")
    commit(muscle)
    git(stack, "add", "components/openXmuscle")
    with pytest.raises(ComponentError, match="gitlink for components/openXmuscle"):
        code_root("openxfoundry", stack)


def test_missing_checkout_never_falls_back_to_ambient_source(tmp_path):
    import sys

    scripts = tmp_path / "scripts"
    scripts.mkdir()
    helper = SCRIPT.with_name("factory_components.py")
    (scripts / helper.name).write_bytes(helper.read_bytes())
    (scripts / "openxmind.py").write_text("raise AssertionError('ambient module ran')")
    result = subprocess.run(
        [sys.executable, "-B", "-c", "from factory_components import load; load('openxmind')"],
        cwd=scripts, text=True, capture_output=True, check=False,
    )
    assert result.returncode != 0
    assert "git submodule update --init --recursive -- components" in result.stderr
    assert "ambient module ran" not in result.stderr


def test_loader_ignores_unchecked_bytecode_for_package_and_children(leaf):
    import py_compile
    import shutil
    import sys

    def source(repo, name):
        module = repo / "src/openxmind"
        module.mkdir(parents=True)
        (repo / ".gitignore").write_text("__pycache__/\n")
        for file, content in [
            ("__init__.py", "from .tracking import value"),
            ("tracking.py", "value = 42"),
        ]:
            path = module / file
            path.write_text("raise AssertionError('stale bytecode')")
            py_compile.compile(str(path), doraise=True,
                               invalidation_mode=py_compile.PycInvalidationMode.UNCHECKED_HASH)
            path.write_text(content + "\n")
        git(repo, "add", "src", ".gitignore")

    def assembly(repo, name):
        mount(repo, "code", name + "-code", source)

    mount(leaf, "components/openXmind", "openXmind", assembly)
    commit(leaf)
    scripts = leaf / "scripts"
    scripts.mkdir()
    shutil.copyfile(SCRIPT.with_name("factory_components.py"), scripts / "factory_components.py")
    cmd = [sys.executable, "-B", "-c"]
    subprocess.run(cmd + [
        "from factory_components import load; assert load('openxmind').value == 42"
    ], cwd=scripts, check=True)
    foreign = subprocess.run(cmd + [
        "import sys; sys.modules['openxmind.tracking'] = object(); "
        "from factory_components import load; load('openxmind')"
    ], cwd=scripts, text=True, capture_output=True, check=False)
    assert foreign.returncode != 0
    assert "Foreign package" in foreign.stderr


@pytest.mark.parametrize(("command", "arguments"), [
    ("validate-council-convening.py", []),
    ("check-headless-architecture.py", []),
    ("validate-headless-profile.py", ["--declaration", "a", "--inventory", "b", "--json"]),
    ("validate-headless-evidence.py", ["--scope", "a", "--report", "b", "--json"]),
    ("validate-omnigate-rings.py", ["--all"]),
])
def test_missing_runtime_is_a_dependency_failure(command, arguments):
    import json
    import sys

    result = subprocess.run(
        [sys.executable, "-B", SCRIPT.with_name(command), *arguments],
        env={"PATH": ""}, text=True, capture_output=True, check=False,
    )
    assert result.returncode == 2
    assert "Traceback" not in result.stderr
    if "headless" in command:
        assert json.loads(result.stdout)["status"] == "blocked"
    else:
        assert not result.stdout
        assert "unavailable" in result.stderr or "Cannot verify" in result.stderr

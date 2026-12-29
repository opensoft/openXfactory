import shutil

from scripts.headless_profile import package
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "scripts/headless_profile/data"
EX = DATA / "examples"


def sample(name):
    return json.loads((EX / (name + ".json")).read_text())


@pytest.fixture
def bundle(tmp_path):
    src = ROOT / "scripts"
    shutil.copytree(
        src / "headless_profile",
        tmp_path / "scripts/headless_profile",
        ignore=shutil.ignore_patterns("__pycache__"),
    )
    shutil.copy(src / "validate-headless-profile.py", tmp_path / "scripts")
    for path in [package.LOADER, *package.runtime_files()]:
        member = tmp_path / path
        member.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / path, member)
    return tmp_path


@pytest.mark.parametrize("case_id", ["R02", "R03"])
def test_scenario(case_id, bundle):
    previous = package.build(ROOT)
    assert previous == package.build(bundle)
    approved = package.digest(previous)
    table = bundle / "scripts/headless_profile/data/worker.json"
    table.write_bytes(table.read_bytes() + b" ")
    other = package.build(bundle)
    assert previous != other
    if case_id == "R02":
        with pytest.raises(ValueError, match="substitution"):
            package.verify(bundle, approved, "1.0.0", set())
    else:
        bad = package.digest(table.read_bytes())
        with pytest.raises(ValueError, match="worker.json"):
            package.verify(bundle, package.digest(other), "1.0.0", {bad})
    assert package.verify(ROOT, approved, "1.0.0", set()) == previous
    with pytest.raises(ValueError, match="withdrawn"):
        package.verify(ROOT, approved, "1.0.0", {approved})


def test_untrusted_or_incompatible(bundle):
    check_component_substitution(bundle)
    approved = package.digest(package.build(bundle))
    with pytest.raises(ValueError, match="incompatible"):
        package.verify(bundle, approved, "1.1.0", set())
    with pytest.raises(ValueError):
        package.verify(bundle, approved, "1.0.0", None)
    root = bundle / "scripts/headless_profile"
    extra = root / "other.py"
    extra.write_text("pass")
    with pytest.raises(ValueError, match="membership"):
        package.build(bundle)
    extra.unlink()
    path = root / "evaluate.py"
    path.unlink()
    with pytest.raises(ValueError, match="membership"):
        package.build(bundle)
    path.symlink_to(ROOT / "scripts/headless_profile/evaluate.py")
    with pytest.raises(ValueError, match="unsafe"):
        package.build(bundle)


def check_component_substitution(bundle):
    path = next(iter(package.runtime_files()))
    component = bundle / path
    approved = package.digest(package.build(bundle))
    original = component.read_bytes()
    withdrawn = {package.digest(original)}
    with pytest.raises(ValueError, match="withdrawn"):
        package.verify(bundle, approved, "1.0.0", withdrawn)
    component.write_bytes(original + b" ")
    with pytest.raises(ValueError, match="substitution"):
        package.verify(bundle, approved, "1.0.0", set())
    component.unlink()
    with pytest.raises(ValueError, match="unsafe-member"):
        package.build(bundle)
    component.write_bytes(original)

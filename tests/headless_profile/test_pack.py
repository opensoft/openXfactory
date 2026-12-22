import subprocess
from pathlib import Path
import pytest

from scripts.headless_profile import pack
from scripts.headless_profile.document import Finding

ROOT = Path(__file__).resolve().parents[2]


def domain(tmp_path):
    (tmp_path / "schemas").mkdir()
    (tmp_path / "schemas/README.md").write_text("")
    (tmp_path / "workflows").mkdir()
    (tmp_path / "stack.yaml").write_text("schemas: {}\nworkflows: {}\n")
    return tmp_path


@pytest.mark.parametrize("case_id", ["K01", "K15", "K16", "K17", "K18", "K19"])
def test_scenario(case_id, tmp_path):
    repo = domain(tmp_path)
    if case_id == "K01":
        commands = pack.recipe(repo, ROOT, ROOT, tmp_path / "out")
        assert len(commands) == 5 and all(Path(c[1]).parent == ROOT / "scripts" for c in commands)
    elif case_id == "K15":
        ref = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        assert pack.execute(repo, ROOT, ref, None, False, None, set(), None, tmp_path / "run") == 4
    elif case_id == "K16":
        (repo / "scripts").mkdir()
        (repo / "scripts" / pack.CORE[0]).write_text("copied")
        with pytest.raises(Finding, match="copied"):
            pack.recipe(repo, ROOT, None, tmp_path / "out")
    elif case_id == "K17":
        commands = pack.recipe(repo, ROOT, None, tmp_path / "out")
        assert len(commands) == 4 and Path(commands[1][2]) == repo / "workflows"
        assert Path(commands[2][1]).name == "check-openxfactory-pin.py"
        assert all("validate-domain-openxfactory-pins" not in c[1] for c in commands)
    else:
        commands = pack.recipe(repo, ROOT, ROOT, tmp_path / "run")
        failed = 3 if case_id == "K18" else 4
        calls = []

        def runner(cmd, **opts):
            calls.append(cmd)
            return subprocess.CompletedProcess(cmd, 1 if cmd == commands[failed] else 0)

        with pytest.raises(Finding, match="failed"):
            pack.invoke(commands, runner)
        assert calls == commands[: failed + 1]


def test_no_skipped_fifth(tmp_path):
    cmds = pack.recipe(domain(tmp_path), ROOT, ROOT, tmp_path / "out")
    with pytest.raises(Finding, match="missing"):
        pack.invoke(cmds, lambda cmd, **kw: subprocess.CompletedProcess(cmd, 0, stdout=b""))

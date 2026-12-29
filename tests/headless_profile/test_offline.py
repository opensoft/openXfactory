import hashlib
import shutil
import subprocess
import sys

import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "scripts/headless_profile/data"
EX = DATA / "examples"


def sample(name):
    return json.loads((EX / (name + ".json")).read_text())


@pytest.mark.parametrize("case_id", ["R01"])
def test_scenario(case_id, tmp_path):
    # Only the interpreter and the selected table are installed.
    table = DATA / "tracking.json"
    command = [sys.executable, DATA.parent / "evaluate.py", "--export"]
    for args in (["../tracking"], ["tracking", "../outside"]):
        assert subprocess.run(command + args, cwd=tmp_path, timeout=30).returncode == 2
    assert not list(tmp_path.iterdir())
    subprocess.run(command + ["tracking"], cwd=tmp_path, check=True, timeout=30)
    assert subprocess.run(command + ["tracking"], cwd=tmp_path, timeout=30).returncode == 2
    tmp_path = tmp_path / "offline-tracker"
    assert sorted(p.relative_to(tmp_path).as_posix() for p in tmp_path.rglob("*") if p.is_file()) == [
        "data/tracking.json", "evaluate.py"
    ]
    assert (tmp_path / "data/tracking.json").read_bytes() == table.read_bytes()
    suite = json.loads((DATA / "tracking-vectors.json").read_bytes())
    base = suite["base"]
    policy = {k: base[k] for k in json.loads(table.read_bytes())["policy"]}
    state = {k: v for k, v in base.items() if k not in policy}
    req = dict(
        table="tracking",
        edition=1,
        digest=hashlib.sha256(table.read_bytes()).hexdigest(),
        state=state,
        policy=policy,
    )
    for interp, file in [(sys.executable, "evaluate.py"), ("node", "evaluate.mjs")]:
        if file == "evaluate.mjs":
            shutil.copy(DATA.parent / file, tmp_path)
        for changes, expected in [
            ({}, "poll"),
            ({"status": "lost-ack"}, "retry"),
            ({"attempt": 3}, "stop"),
            ({"handle": False}, "reconcile"),
        ]:
            raw = json.dumps(req | {"state": state | changes}).encode()
            result = json.loads(
                subprocess.check_output(
                    [interp, file],
                    input=raw,
                    cwd=tmp_path,
                    timeout=30,
                    env={"PATH": str(Path(shutil.which(interp)).parent)},
                )
            )
            assert result["decision"] == expected and result["effects"] == 0
            assert result["delay"] == (2 if expected in ("poll", "retry") else 0)
        (tmp_path / file).unlink()


def test_static_command(tmp_path):
    def invoke(profile):
        p = tmp_path / "declaration.json"
        p.write_text(json.dumps(profile))
        result = subprocess.run(
            [
                sys.executable,
                ROOT / "scripts/validate-headless-profile.py",
                "--inventory",
                EX / "durable-inventory.json",
                "--declaration",
                p,
                "--json",
            ],
            timeout=30,
            capture_output=True,
        )
        return result.returncode, json.loads(result.stdout)

    profile = sample("durable")
    profile["overlay"]["max_attempts"] = 1
    assert invoke(profile) == (0, {"scope": "offline", "status": "pass"})
    for name in ["unknown-role", "wrong-version", "malformed-input", "unmapped-route"]:
        p = sample("durable")
        p["bindings"][0].update(sample(name)["patch"])
        assert invoke(p)[0] == 1
    profile["overlay"]["human_only"] = False
    assert invoke(profile) == (1, {"reason": "weaker-overlay", "status": "fail"})


def test_semantic_guards():
    from scripts.headless_profile.validation import validate

    for attack in ["pin", "ownership", "grant", "coverage", "window", "job", "withdrawals"]:
        p, inv = sample("durable"), sample("durable-inventory")
        if attack == "pin":
            p["pilot"]["commit"] = p["release"]["commit"]
        elif attack == "ownership":
            p["approval"]["owner"] = inv["callers"][0]["owner"]
        elif attack == "grant":
            inv["callers"][0]["identity"] = inv["callers"][1]["identity"]
        elif attack == "coverage":
            inv["callers"][0]["requests"].pop()
        elif attack == "window":
            p["compatibility"]["ingress"]["end"] = 2
        elif attack == "job":
            inv["jobs"][0]["grant"] = "wrong"
        else:
            p["withdrawals"] = "f" * 64
        with pytest.raises(ValueError):
            validate(p, inv)

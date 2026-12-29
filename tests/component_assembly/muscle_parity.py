"""Exercise the verified xMuscle selection against public worker examples."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import pytest

from scripts.headless_profile import evaluate

ROOT = Path(__file__).resolve().parents[2]
REFERENCE = ROOT / "scripts/headless_profile"
MUSCLE = ROOT / "components/openXmuscle/code"


def invoke(*args, payload=None):
    return subprocess.run(
        [sys.executable, "-I", "-B", str(MUSCLE / "run.py"), *args],
        input=payload, capture_output=True, check=False, timeout=120,
    )


def test_worker_decisions_match_both_reference_readers():
    from scripts.headless_profile.provider_double import Observer
    from openxmuscle.provider_double import Observer as SelectedObserver

    assert Observer.handle is SelectedObserver.handle
    assert Path(evaluate.engine("worker").__file__) == MUSCLE / "src/openxmuscle/evaluate.py"
    for name in ("worker.json", "worker-vectors.json"):
        assert (MUSCLE / "src/openxmuscle/data" / name).read_bytes() == (
            REFERENCE / "data" / name
        ).read_bytes()
    raw = (REFERENCE / "data/worker.json").read_bytes()
    table = json.loads(raw)
    suite = json.loads((REFERENCE / "data/worker-vectors.json").read_bytes())
    assert len(suite["cases"]) == 43
    for case in suite["cases"]:
        fields = suite["base"] | case["patch"]
        request = {
            "table": "worker",
            "edition": 1,
            "digest": sha256(raw).hexdigest(),
            "state": {k: v for k, v in fields.items() if k not in table["policy"]},
            "policy": {k: fields[k] for k in table["policy"]},
        }
        payload = json.dumps(request).encode()
        node = subprocess.run(
            ["node", str(REFERENCE / "evaluate.mjs")],
            input=payload, capture_output=True, check=False, timeout=30,
        )
        selected = invoke("--engine", "independent", "--scenario", "normal",
                          "--stdin", payload=payload)
        if case["expected"] is None:
            with pytest.raises(ValueError):
                evaluate.decide(request)
            assert node.returncode == selected.returncode == 2, case["id"]
            assert not node.stdout and not selected.stdout
            continue
        assert node.returncode == selected.returncode == 0, case["id"]
        expected = evaluate.decide(request)
        assert expected["decision"] + ":" + expected["reason"] == case["expected"]
        report = json.loads(selected.stdout)
        assert report["status"] == "completed" and report["executions"] == 1
        for result in (json.loads(node.stdout), report["result"]):
            assert json.dumps(expected, sort_keys=True) == json.dumps(result, sort_keys=True), case["id"]


def test_mounted_engines_agree_and_revocation_prevents_work():
    def run(engine, scenario):
        process = invoke("--engine", engine, "--scenario", scenario)
        assert process.returncode == 0, process.stderr
        report = json.loads(process.stdout)
        assert (report["engine"], report["scenario"]) == (engine, scenario)
        return report

    independent = run("independent", "duplicate")
    managed = run("foundry", "R12/transfer")
    assert independent["status"] == managed["status"] == "completed"
    assert independent["executions"] == managed["executions"] == 1
    assert independent["evidence"]["submissions"] == 2
    assert independent["evidence"]["effects"] == 1
    suite = json.loads((REFERENCE / "data/worker-vectors.json").read_bytes())
    expected = {
        "table": "worker",
        "digest": sha256((REFERENCE / "data/worker.json").read_bytes()).hexdigest(),
        "cases": {case["id"]: case["expected"] or "invalid" for case in suite["cases"]},
        "effects": 0,
    }
    assert len(expected["cases"]) == 43
    for report in (independent, managed):
        assert json.dumps(report["result"], sort_keys=True) == json.dumps(expected, sort_keys=True)
    blocked = run("foundry", "R11/recheck")
    assert blocked["status"] == "blocked"
    assert blocked["executions"] == 0
    assert blocked["result"] is None

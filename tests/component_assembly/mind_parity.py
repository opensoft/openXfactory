"""Check the selected xMind against public rules, vectors and scoped evidence."""

from hashlib import sha256
import json
import operator
from pathlib import Path
import subprocess
import sys

import pytest

from scripts.council_convening import predicates, resolution
from scripts.factory_components import load
from scripts.headless_profile import evaluate

ROOT = Path(__file__).resolve().parents[2]
REFERENCE = ROOT / "scripts/headless_profile"
DATA = REFERENCE / "data"
MIND = ROOT / "components/openXmind/code/src/openxmind"
MESH = ROOT / "components/openXmesh/code/src/openxmesh"
RESOLUTION = ROOT / "contracts/council-convening/conformance/vectors/resolution"
TABLE = (DATA / "tracking.json").read_bytes()
TRACKING = json.loads(TABLE)
SUITE = json.loads((DATA / "tracking-vectors.json").read_bytes())


@pytest.fixture
def mind():
    openxmind = load("openxmind")
    assert evaluate.engine("tracking") is openxmind.tracking
    assert predicates.council is openxmind.council
    assert resolution.expected_roster is openxmind.council.expected_roster

    assert Path(openxmind.__file__).resolve() == MIND / "__init__.py"
    return openxmind


def same_json(actual, expected):
    # JSON distinguishes a boolean from an integer even where Python does not.
    return json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)


def request(patch):
    fields = SUITE["base"] | patch
    keys = TRACKING["policy"]
    return dict(table="tracking", edition=1, digest=sha256(TABLE).hexdigest(),
                state={k: v for k, v in fields.items() if k not in keys},
                policy={k: fields[k] for k in keys})


def test_tracking_inputs(mind):
    assert mind.DIGEST == sha256(TABLE).hexdigest()
    assert len(SUITE["cases"]) == 35
    for name in ("tracking.json", "tracking-vectors.json"):
        assert (MIND / "data" / name).read_bytes() == (DATA / name).read_bytes()


def trace_for(fields):
    node = "access"
    trace = []
    while node in TRACKING["nodes"]:
        row = TRACKING["nodes"][node]
        # Reconstruct the trace independently. Different paths can yield
        # exactly the same action and reason (lost key vs lost handle).
        field, op, operand = row[:3]
        if op == "fits":
            elapsed, limit = operand
            held = fields[field] + fields[elapsed] <= fields[limit]
        else:
            right = fields[operand[1:]] if str(operand).startswith("$") else operand
            held = {"eq": operator.eq, "lt": operator.lt, "le": operator.le}[op](fields[field], right)
        trace.append(dict(node=node, field=row[0], held=held))
        node = row[3 if held else 4]
    return trace


@pytest.mark.parametrize("case", SUITE["cases"], ids=lambda c: c["id"])
def test_tracking_decision(mind, case):
    data = request(case["patch"])
    node = subprocess.run(
        ["node", str(REFERENCE / "evaluate.mjs")], input=json.dumps(data).encode(),
        capture_output=True, check=False, timeout=30,
    )
    if case["expected"] is None:
        with pytest.raises(ValueError):
            evaluate.decide(data)
        with pytest.raises(ValueError):
            mind.decide(data)
        assert node.returncode == 2 and not node.stdout
        return
    assert node.returncode == 0
    expected = evaluate.decide(data)
    assert case["expected"] == expected["decision"] + ":" + expected["reason"]
    assert expected["effects"] == 0
    actual = mind.decide(data)
    assert same_json(actual.pop("trace"), trace_for(data["state"] | data["policy"]))
    for result in (actual, json.loads(node.stdout)):
        assert same_json(result, expected)


def accepted_councils():
    for path in sorted(RESOLUTION.glob("*.json")):
        vector = json.loads(path.read_bytes())
        if vector["expected"]["outcome"] == "accept":
            yield vector


def test_council_projections(mind):
    cases = list(accepted_councils())
    assert len(cases) == 16
    for vector in cases:
        prov = vector["inputs"]["record"]["required_seats_provenance"]
        rules = [{k: v for k, v in c.items() if k != "held"} for c in prov["conditions"]]
        plan = mind.plan(dict(standing_seats=prov["standing_seats"], conditions=rules,
                              facts=prov["consumed_facts"]))
        conditions = [{k: v for k, v in c.items() if k != "parameters"} for c in prov["conditions"]]
        expected = dict(required_seats=vector["expected"]["derived"]["required_seats"],
                        conditions=conditions, effects=0)
        assert same_json(plan, expected), vector["case_id"]


def test_evidence_is_not_verification(mind):
    openxmesh = load("openxmesh")

    assert Path(openxmesh.__file__).resolve() == MESH / "__init__.py"
    # The host initiates a fixed offline simulation before routing its evidence.
    worker = ROOT / "components/openXmuscle/code/run.py"
    process = subprocess.run(
        [sys.executable, "-I", "-B", str(worker), "--engine", "foundry",
         "--scenario", "R12/transfer"], check=True, capture_output=True, timeout=120,
    )
    report = json.loads(process.stdout)
    assert report["executions"] == 1

    def read(message):
        assert message.reference == "report"
        return openxmesh.Reply("local-ok", {"item": {
            "status": report["status"], "engine": report["engine"],
        }})

    mesh = openxmesh.Router("read-only", {"reader": read})
    access = openxmesh.Access("client-grant", "machine", "user", "item", "r1",
                              frozenset({"evidence"}), frozenset({"status"}))
    message = dict(correlation="result", version="1.0.0", operation="evidence", effect="read",
                   transport="http", path="/v1/evidence", job="none", subject="item",
                   revision="r1", reference="report")
    receipt = mesh.send(json.dumps(message).encode(), access)
    assert receipt["evidence"] == {"status": "completed"}
    status = {"completed": "settled"}[receipt["evidence"]["status"]]
    pending = mind.decide(request(dict(status=status, verified=False)))
    assert (pending["decision"], pending["reason"], pending["effects"]) == (
        "reconcile", "evidence", 0
    )

    # Only the host can check the actual worker result and attest to cleanup.
    cases = json.loads((DATA / "worker-vectors.json").read_bytes())["cases"]
    expected = {c["id"]: c["expected"] or "invalid" for c in cases}
    assert len(expected) == 43 and report["result"]["cases"] == expected
    assert report["result"]["digest"] == sha256((DATA / "worker.json").read_bytes()).hexdigest()
    assert report["result"]["effects"] == 0
    finishing = mind.decide(request(dict(status=status, verified=True, cleanup=False)))
    assert (finishing["decision"], finishing["reason"]) == ("reconcile", "cleanup")
    done = mind.decide(request(dict(status=status, verified=True, cleanup=True)))
    assert (done["decision"], done["reason"], done["effects"]) == ("stop", "verified", 0)


def test_tracking_requires_only_the_mind_selection(monkeypatch):
    selected = []

    def mind_only(name):
        selected.append(name)
        assert name == "openxmind"
        return load(name)

    monkeypatch.setattr(evaluate, "load", mind_only)
    raw = json.dumps(request({})).encode()
    assert evaluate.decide(evaluate.decode(raw))["decision"] == "poll"
    assert selected
    with pytest.raises(ValueError):
        evaluate.decode(b'{"table":"tracking",' + raw[1:])

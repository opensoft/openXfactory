"""Exercise the verified xMesh selection against the public reference and worker."""

from dataclasses import replace
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import Mock

import pytest

from scripts.headless_profile import bindings, disclosure, document

ROOT = Path(__file__).resolve().parents[2]
MESH = ROOT / "components/openXmesh/code/src/openxmesh"
WORKER = ROOT / "components/openXmuscle/code/run.py"
SAMPLE = dict(correlation="case", version="1.0.0", operation="evidence", effect="read",
              transport="http", path="/v1/evidence", job="none", subject="item",
              revision="r1", reference="report")


@pytest.fixture
def mesh():
    import openxmesh

    assert Path(openxmesh.__file__).resolve() == MESH / "__init__.py"
    return openxmesh


def client(mesh):
    return mesh.Access("client-grant", "machine", "user", "item", "r1",
                       frozenset({"evidence"}), frozenset({"status"}))


def test_pilot_inputs_and_decision_delivery(mesh):
    source = document.DATA.parent
    assert bindings.translate is mesh.bindings.translate
    assert bindings.check_bindings is mesh.bindings.check_bindings
    assert bindings.discover is mesh.bindings.discover
    assert document.load_pair is mesh.document.load_pair
    assert disclosure.deliver is mesh.park
    assert disclosure.project is mesh.disclosure.project
    for name in ("data/declaration.schema.json",
                 "data/inventory.schema.json", "data/examples/read-only.json",
                 "data/examples/read-only-inventory.json", "data/examples/durable.json",
                 "data/examples/durable-inventory.json"):
        assert (MESH / name).read_bytes() == (source / name).read_bytes(), name
    packet = dict(situation="held", evidence="report", options={"one": "wait"},
                  recommendation="one", silence="blocked")
    assert mesh.park(packet) == disclosure.deliver(packet) == "parked"
    with pytest.raises(ValueError):
        disclosure.deliver(packet | {"silence": "proceed"})


@pytest.mark.parametrize("mode,count", [("read-only", 7), ("durable", 13)])
def test_declared_routes_and_outcomes(mesh, mode, count):
    examples = document.DATA / "examples"
    profile, inventory = document.load_pair(examples / f"{mode}.json",
                                            examples / f"{mode}-inventory.json")
    bindings.check_bindings(profile, inventory)
    receivers = {key: Mock() for key in ("reader", "writer")}
    router = mesh.Router(mode, receivers)
    calls = 0
    for caller in inventory["callers"]:
        permitted = frozenset(r["operation"] for r in caller["requests"])
        access = replace(client(mesh), identity=caller["identity"], principal=caller["principal"],
                         owner=caller["owner"], operations=permitted)
        expected = dict(versions=profile["versions"], available=True,
                        actions=dict.fromkeys(permitted, "r1"))
        assert bindings.discover(profile, expected["actions"], permitted) == expected
        assert router.available(access) == expected
        for request in caller["requests"]:
            service = "reader" if request["effect"] == "read" else "writer"
            receiver = receivers[service]
            for outcome in profile["outcomes"]:
                calls += 1
                message = SAMPLE | request | {"correlation": str(calls)}
                del message["alias"]
                receiver.return_value = mesh.Reply(outcome["code"])
                receipt = router.send(json.dumps(message).encode(), access)
                assert vars(receiver.call_args.args[0]) == message
                assert receipt == dict(correlation=str(calls), operation=request["operation"],
                                       result=outcome["result"],
                                       replay=False, evidence={})
    assert calls == count * 9 == sum(r.call_count for r in receivers.values())


def test_worker_evidence_and_replay(mesh):
    # The host runs a fixed offline scenario before routing. No input can launch a worker.
    process = subprocess.run(
        [sys.executable, "-I", "-B", str(WORKER), "--engine", "foundry",
         "--scenario", "R12/transfer"],
        check=True, capture_output=True, timeout=120,
    )
    report = json.loads(process.stdout)
    assert report["status"] == "completed" and report["executions"] == 1
    records = {"item": {"status": report["status"], "engine": report["engine"]},
               "another": {"status": "withheld"}}
    read = Mock(return_value=mesh.Reply("local-ok", records))
    router = mesh.Router("read-only", {"reader": read})
    access = client(mesh)
    raw = json.dumps(SAMPLE).encode()
    with pytest.raises(mesh.Finding):
        router.send(raw, replace(access, revision="r2"))
    read.assert_not_called()
    receipt = router.send(raw, access)
    expected = disclosure.project("evidence", records, {"item": access.fields}, "item")
    assert receipt["evidence"] == expected["item"] == {"status": "completed"}
    replay = receipt | dict(replay=True, evidence={})
    assert router.send(raw, access) == replay
    assert router.send(raw, replace(access, fields=frozenset())) == replay
    with pytest.raises(mesh.Finding):
        router.send(raw, replace(access, operations=frozenset()))
    read.assert_called_once()

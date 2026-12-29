import json
import pytest

from scripts.headless_profile.provider_double import Observer


def test_reconnect_dedup_and_late_rejection():
    with Observer() as p:
        p.configure("a", dedup=True)
        op = dict(op="send", ref="a", challenge="run", generation=1)
        for _ in range(2):
            with p.channel() as wire:
                wire.sendall(json.dumps(op).encode() + b"\n")
                assert json.loads(wire.recv(4096))["status"] == "accepted"
        assert p.count("a") == (2, 1)
        p.configure("b", hold=True)
        assert p.handle(op | {"ref": "b"})["status"] == "held"
        assert p.count("b") == (1, 0)
        p.handle(dict(op="fence", ref="b", generation=2))
        assert p.release("b")["status"] == "rejected"
        assert p.count("b") == (1, 0)
    assert p.closed


@pytest.mark.parametrize("fault,expected", [("reject", (1, 0)), ("lose", (1, 1)), ("hold", (1, 0))])
def test_faults(fault, expected):
    with Observer() as provider:
        provider.configure("id", **{fault: True})
        provider.handle(dict(op="send", ref="id", generation=1, challenge="one"))
        assert provider.count("id") == expected
        if fault == "hold":
            assert provider.release("id")["status"] == "accepted"
            assert provider.count("id") == (1, 1)

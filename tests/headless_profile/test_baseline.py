import hashlib
import subprocess

import pytest

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FEATURE = ROOT / "specs/050-headless-factory-profile"
CHANGE = "standardize-headless-api-first-factories"
PACKET = "openspec/changes/" + CHANGE
DATA = ROOT / "scripts/headless_profile/data"

REV = "990ef6ef921613ff839fae81eda6350d1a6ee6aa"
TREE = "adff605c25f0b64f05dc6dbdbe1717b1428dfbaa"
DIGEST = "6c06273da4cbee68100721eae22e40343501dc1d25b5de47cb386347b3f72d56"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def verify(rev, packet):
    assert git("rev-parse", "--verify", rev + "^{tree}").decode().strip() == TREE
    assert hashlib.sha256(packet).hexdigest() == DIGEST
    rows = [line.split("  ") for line in packet.decode().splitlines()]
    assert len(rows) == len({path for _, path in rows}) == 13
    for digest, path in rows:
        assert hashlib.sha256(git("show", rev + ":" + path)).hexdigest() == digest


def test_approved_bytes_and_decision():
    packet = git("show", REV + ":" + PACKET + "/review/packet.sha256")
    verify(REV, packet)
    with pytest.raises(AssertionError):
        verify(REV, packet[:-1])
    with pytest.raises(subprocess.CalledProcessError):
        verify("0" * 40, packet)
    decision = (ROOT / PACKET / "review/ratification.md").read_text()
    record = (FEATURE / "evidence/baseline.md").read_text()
    for fact in (
        REV,
        TREE,
        DIGEST,
        "2026-12-21",
        "Brett Heap",
        "opt-in profile",
        "three pilot plans",
        "codeXfactory",
        "opsXfactory",
        "medXfactory",
    ):
        assert fact in decision and fact in record
    assert "13" in record and "No deployment" in record
    assert "evidence/baseline.md" in (ROOT / "README.md").read_text()

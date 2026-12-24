"""Exercise both retained v1 examples and the distinct ring binding candidate."""

import hashlib
import json
from copy import deepcopy
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator, FormatChecker

from scripts.omnigate_rings.enrollment import CANDIDATE, bindings, check_request

ROOT = Path(__file__).resolve().parents[2]
REQUEST = json.loads((CANDIDATE / "request.json").read_text())
LEASE = json.loads((CANDIDATE / "lease.json").read_text())


def trusted():
    return deepcopy(LEASE) | {
        "verified": True,
        "active": True,
        "deadline": LEASE["expires"],
    }


@pytest.mark.parametrize(
    "principal",
    [
        {"kind": "managed", "subject": "device-2", "tenant": "tenant-1"},
        {"kind": "personal", "subject": "person-1"},
    ],
)
def test_host_projects_separate_051_bindings(principal):
    check_request(REQUEST)
    assert REQUEST["workers"] == LEASE["workers"]
    rows = bindings(
        LEASE | {"principal": principal},
        authority=trusted() | {"principal": principal},
        now=100,
    )
    schema = ROOT / "scripts/omnigate_rings/data/schemas/binding.json"
    reader = Draft202012Validator(
        json.loads(schema.read_text()), format_checker=FormatChecker()
    )
    assert [row["rings"] for row in rows] == [["clinic-a"], ["med-community"]]
    for row in rows:
        reader.validate(row)


@pytest.mark.parametrize(
    "estate,digest",
    [
        ("fleet", "bd28fe64cfbd8ca62573da474feab050d3596822e289449f427f7b6b4db3719c"),
        ("temp", "d9878f62c735915c58c7ab66c128417523bf6e8544e15d9a4a9ce94c8eb19514"),
    ],
)
def test_no_upgrade(estate, digest):
    path = (
        ROOT
        / "contracts/worker-enrollment/examples"
        / f"{estate}-enrollment-request.example.yaml"
    )
    wire = path.read_bytes()
    assert hashlib.sha256(wire).hexdigest() == digest
    with pytest.raises(ValueError):
        check_request(yaml.safe_load(wire))


@pytest.mark.parametrize(
    "patch",
    [
        {"version": 1},
        {"version": ["v1", "ring-binding.candidate.1"]},
        {"version": "future"},
        {"workers": []},
        {"action": "revoke"},
        {"runner_group": "default"},
        {"verified": True},
        {"principal": LEASE["principal"]},
        {"expected_generation": 0.0},
        {
            "workers": REQUEST["workers"]
            + [REQUEST["workers"][0] | {"ring": "clinic-b"}]
        },
    ],
)
def test_invalid_request(patch):
    with pytest.raises(ValueError):
        check_request(REQUEST | patch)


def test_revoke_without_grants():
    check_request(
        REQUEST | {"action": "revoke", "workers": [], "expected_generation": 1}
    )


@pytest.mark.parametrize(
    "patch",
    [
        {"verified": False},
        {"verified": 1},
        {"active": False},
        {"generation": 2},
        {"generation": True},
        {"host": "other"},
        {"installation": "other"},
        {"policy": "other"},
        {"principal": {"kind": "personal", "subject": "other"}},
        {"approval": "other"},
        {"deadline": LEASE["expires"] - 1},
        {"workers": LEASE["workers"][:1]},
        {
            "workers": [
                LEASE["workers"][0] | {"profile": "windows"},
                LEASE["workers"][1],
            ]
        },
    ],
)
def test_no_implicit_scope(patch):
    with pytest.raises(ValueError):
        bindings(LEASE, authority=trusted() | patch, now=1)


@pytest.mark.parametrize(
    "principal",
    [
        {"kind": "personal", "subject": "person", "tenant": "company"},
        {"kind": "managed", "subject": "device"},
        {"kind": "engineer", "subject": "p"},
    ],
)
def test_disjoint_routes(principal):
    with pytest.raises(ValueError):
        bindings(
            LEASE | {"principal": principal},
            authority=trusted() | {"principal": principal},
            now=1,
        )


def test_expiry_exclusive():
    with pytest.raises(ValueError):
        bindings(LEASE, authority=trusted(), now=LEASE["expires"])

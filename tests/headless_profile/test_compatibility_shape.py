import json
from pathlib import Path

from jsonschema import Draft202012Validator

DATA = Path(__file__).resolve().parents[2] / "scripts/headless_profile/data"


def validator():
    schema = json.loads((DATA / "compatibility.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def test_bounded_tuple_and_history():
    check = validator()
    h = "0" * 64
    parts = {
        k: dict(version="1.0.0", digest=h) for k in "client api worker ingress queue store".split()
    }
    first = dict(type="first", empty_proof=h, withdrawal_rehearsal=h, cross_version="pending")
    later = dict(type="upgrade", previous=parts, archive=h, eligible=parts, forward=h, rollback=h)
    value = dict(
        schema_version=1,
        kind="compatibility",
        candidate=parts,
        history=first,
        pending_work=h,
        withdrawals=h,
        ingress=dict(
            start=0,
            end=60,
            longest_cadence=60,
            unknown_calls=0,
            gaps=0,
            calls=0,
            coverage=h,
            owner="owner",
            restoration=h,
        ),
    )
    for history in [first, later]:
        check.validate(dict(value, history=history))
        for key in history:
            assert not check.is_valid(
                dict(value, history={k: v for k, v in history.items() if k != key})
            )
    for key in parts:
        assert not check.is_valid(
            dict(value, candidate={k: v for k, v in parts.items() if k != key})
        )
    for bad in [0, 2**31, None, "forever"]:
        assert not check.is_valid(dict(value, ingress=dict(value["ingress"], end=bad)))

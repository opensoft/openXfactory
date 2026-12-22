import json
from pathlib import Path

from jsonschema import Draft202012Validator

DATA = Path(__file__).resolve().parents[2] / "scripts/headless_profile/data"


def validator():
    schema = json.loads((DATA / "inventory.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def test_pilot_requires_accountable_callers():
    check = validator()
    caller = dict(
        name="reader",
        identity="one",
        principal="machine",
        owner="owner",
        cadence_seconds=60,
        requests=[
            dict(
                path="/v1/list",
                transport="http",
                operation="list",
                version="1.0.0",
                alias="item",
                effect="read",
                job="none",
            )
        ],
    )
    record = dict(
        schema_version=1,
        kind="inventory",
        domain="unit",
        stage="pilot",
        review=dict(owner="reviewer", record="a" * 64),
        revision="b" * 40,
        callers=[caller],
        jobs=[],
    )
    check.validate(record)
    check.validate(dict(record, stage="register"))
    for key in caller:
        assert not check.is_valid(
            dict(record, callers=[{k: v for k, v in caller.items() if k != key}])
        )
    for bad in ("", None, "unassigned owner"):
        assert not check.is_valid(dict(record, callers=[dict(caller, owner=bad)]))
    assert not check.is_valid(dict(record, stage="approved"))
    assert not check.is_valid(dict(record, extra=True))

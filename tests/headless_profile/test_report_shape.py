import json
from pathlib import Path

from jsonschema import Draft202012Validator

DATA = Path(__file__).resolve().parents[2] / "scripts/headless_profile/data"


def validator():
    schema = json.loads((DATA / "report.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def test_receipt_requires_observed_assertions_and_redaction():
    check = validator()
    h = "1" * 64
    receipt = dict(
        case="R01",
        caller="reader",
        observed=h,
        expected=["bounded"],
        assertions=1,
        outcome="pass",
        challenge=h,
    )
    data = dict(
        schema_version=1,
        kind="report",
        domain="unit",
        revision="a" * 40,
        profile=h,
        approval=dict(record=h, owner="reviewer"),
        owner="owner",
        environment="offline",
        scope=dict(installation="i", stack="s", layer="l", tenant="t", subject="a", purpose="p"),
        tuples=[h],
        callers=["reader"],
        challenge=h,
        positive=h,
        negative=h,
        receipts=[receipt],
        redaction="references-only",
        cleanup=h,
        reversal=h,
        gaps=[],
    )
    check.validate(data)
    for bad in [
        dict(assertions=0),
        dict(expected=[]),
        dict(payload="raw"),
        dict(observed="raw"),
        dict(challenge="raw"),
        dict(case="missing"),
    ]:
        assert not check.is_valid(dict(data, receipts=[receipt | bad]))
    for key in data:
        assert not check.is_valid({k: v for k, v in data.items() if k != key})

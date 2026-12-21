import json
from pathlib import Path

from jsonschema import Draft202012Validator

DATA = Path(__file__).resolve().parents[2] / "scripts/headless_profile/data"


def validator():
    schema = json.loads((DATA / "recovery.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def test_independent_history_and_ordered_facts():
    check = validator()
    digest = "a" * 64
    r = dict(
        schema_version=1,
        kind="recovery",
        operation="op",
        provider_ref="ref",
        correlation="corr",
        key="key",
        intent=digest,
        checkpoint=dict(
            writer="w", generation=9, attempt=2, job="j", send="possible", credential_ref="grant"
        ),
        expiry=dict(state="unsettled"),
        fence=dict(
            state="confirmed",
            generation=9,
            receipt=digest,
            sequence=2,
            read_sequence=3,
            readback="absent",
            covers_inflight=True,
        ),
        restore=dict(
            independent_inventory=digest,
            issued_ceiling=8,
            through_sequence=9,
            gap_reconciliation=digest,
            replay=digest,
            complete=True,
        ),
    )
    check.validate(r)
    for field in ("checkpoint", "restore", "fence"):
        for key in r[field]:
            assert not check.is_valid(r | {field: {k: v for k, v in r[field].items() if k != key}})
    assert not check.is_valid(dict(r, restore=dict(r["restore"], complete=False)))
    assert not check.is_valid(dict(r, checkpoint=dict(r["checkpoint"], credential="raw")))
    assert not check.is_valid(dict(r, expiry=dict(state="settled")))
    assert not check.is_valid(dict(r, provider_ref=None))

"""Evidence is bounded. It confers no authority to update or resume."""

import copy

import pytest
import yaml

from conftest import FAMILY_DIR, REGISTRY_INSTANCE, adjudicate


SAMPLE = yaml.safe_load(
    (FAMILY_DIR / "examples" / "qa-component-maintenance-receipt.example.yaml")
    .read_text(encoding="utf-8")
)
OPERATION = SAMPLE["operation"]


def registry():
    return yaml.safe_load(REGISTRY_INSTANCE.read_text(encoding="utf-8"))


def resume():
    item = copy.deepcopy(SAMPLE)
    item.update(action="resume", admission="resumed", outcome="resumed")
    item["reconciliation"] = {
        "held_outcome_sha256": "d" * 64,
        "scheduler_pin": item["evidence"]["target_sha256"],
        "portfolio_pin": item["evidence"]["target_sha256"],
        "recovery_pending": False,
    }
    return item


def test_one_enrolled_lane_only():
    entries = {op["operation_id"]: op for op in registry()["operations"]}
    operation = entries.pop(OPERATION)
    assert operation["lanes"] == [{
        "lane_key": "artifact",
        "runner_group": "xfactory-ledgerlinc-qa-browser-workers",
        "dispatch_label": "host-ledgerlinc-qa-cpc-omni001",
        "expected_runner": "xfactory-artifact-cpc-omni001",
    }]
    assert operation["class_constraints"] == {
        "checks_out_code": False, "writes": False,
        "may_reference_secrets": False, "token_scopes": [], "timeout_minutes": 15,
        "component_action": "enrolled-qa-maintenance",
    }
    assert all("component_action" not in op["class_constraints"] for op in entries.values())


@pytest.mark.parametrize("key,value", [
    ("component_action", "enrolled-qa-maintenance"),
    ("worker_profile", OPERATION),
    ("output_schema_ref", "contracts/clearing/qa-component-maintenance-receipt.schema.yaml"),
])
def test_browser_cannot_claim_maintenance(reader, registry_and_docs, key, value):
    doc = registry()
    browser = next(op for op in doc["operations"] if op["operation_id"] == "qa-browser-acceptance")
    target = browser["class_constraints"] if key == "component_action" else browser
    target[key] = value
    findings = adjudicate(reader, registry_and_docs, {}, {}, doc)
    assert "schema" in reader.codes_of(findings.errors)


@pytest.mark.parametrize("field,value", [
    ("writes", True), ("checks_out_code", True), ("may_reference_secrets", True),
    ("token_scopes", ["contents:read"]), ("timeout_minutes", 16),
    ("qa_application_action", "stage-and-accept-one-unposted-invoice"),
    ("expected_runner", "other"), ("dispatch_label", "other"), ("runner_group", "other"),
])
def test_maintenance_cannot_widen_scope(reader, registry_and_docs, field, value):
    doc = registry()
    op = next(op for op in doc["operations"] if op["operation_id"] == OPERATION)
    target = op["lanes"][0] if field in op["lanes"][0] else op["class_constraints"]
    target[field] = value
    findings = adjudicate(reader, registry_and_docs, {}, {}, doc)
    assert "schema" in reader.codes_of(findings.errors)


@pytest.mark.parametrize("action,outcome", [("apply", "applied"), ("recover", "recovered")])
def test_hold_survives_transition(reader, registry_and_docs, action, outcome):
    item = dict(SAMPLE, action=action, outcome=outcome)
    assert not adjudicate(reader, registry_and_docs, {}, {}, item).errors
    item["admission"] = "resumed"
    assert adjudicate(reader, registry_and_docs, {}, {}, item).errors


def test_refusal_has_only_bounded_reason(reader, registry_and_docs):
    item = dict(SAMPLE, outcome="refused", refusal="interrupted", admission="unconfirmed")
    del item["evidence"]
    assert not adjudicate(reader, registry_and_docs, {}, {}, item).errors
    for field, value in [("refusal", "raw text"), ("evidence", SAMPLE["evidence"]), ("admission", "resumed")]:
        assert adjudicate(reader, registry_and_docs, {}, {}, {**item, field: value}).errors


@pytest.mark.parametrize("field,value", [
    ("worker_id", "other"), ("issuer", "browser"), ("workflow_revision", "main"),
    ("approval_request_id", "https://example.invalid"), ("release_sha256", "0" * 63),
    ("dispatch_id", "d\n"), ("run_id", "a" * 129), ("admission", "held"),
    ("action", "apply"), ("command", "example"), ("url", "example"),
    ("path", "example"), ("token", "example"), ("verdict", "pass"), ("refusal", "busy"),
    ("evidence.healthy", False), ("evidence.elapsed_ms", 30000),
    ("evidence.elapsed_ms", -1), ("evidence.measured_sha256", "a" * 64),
    ("evidence.origin_closed", False), ("evidence.member_count", 0),
    ("evidence.raw", "example"), ("reconciliation.scheduler_pin", "d" * 64),
    ("reconciliation.portfolio_pin", "d" * 64), ("reconciliation.recovery_pending", True),
])
def test_reject_inconsistent_resume(reader, registry_and_docs, field, value):
    item = resume()
    target, _, key = field.rpartition(".")
    (item[target] if target else item)[key] = value
    assert adjudicate(reader, registry_and_docs, {}, {}, item).errors


def test_resume_requires_observation_and_reconciliation(reader, registry_and_docs):
    item = resume()
    item["evidence"]["elapsed_ms"] = 29999
    assert not adjudicate(reader, registry_and_docs, {}, {}, item).errors
    for key in ("evidence", "reconciliation", "reservation_sha256"):
        incomplete = item.copy()
        del incomplete[key]
        assert adjudicate(reader, registry_and_docs, {}, {}, incomplete).errors
    for key in item["evidence"]:
        incomplete = copy.deepcopy(item)
        del incomplete["evidence"][key]
        assert adjudicate(reader, registry_and_docs, {}, {}, incomplete).errors


def test_sealed_bundle_cannot_claim_maintenance(reader, registry_and_docs, entries, fixture_origins):
    path = FAMILY_DIR / "examples" / "negative" / "maintenance-source-bundle.yaml"
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    findings = adjudicate(reader, registry_and_docs, entries, fixture_origins, doc)
    assert set(reader.codes_of(findings.errors)) == {"schema", "clearing-maintenance-source-bundle"}

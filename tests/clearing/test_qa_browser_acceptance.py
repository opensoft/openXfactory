"""The browser acceptance receipt carries only bounded, correlated evidence."""

from __future__ import annotations

import copy

import pytest
import yaml

from conftest import FAMILY_DIR, REGISTRY_INSTANCE, adjudicate


EXAMPLE = FAMILY_DIR / "examples" / "qa-browser-acceptance-receipt.example.yaml"
SAMPLE = yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))


def test_browser_acceptance_is_separate_from_preflight():
    registry = yaml.safe_load(REGISTRY_INSTANCE.read_text(encoding="utf-8"))
    operations = {entry["operation_id"]: entry for entry in registry["operations"]}
    operation = operations["qa-browser-acceptance"]
    assert operation["lanes"] == operations["qa-workload-preflight"]["lanes"]
    assert operation["class_constraints"] == {
        "checks_out_code": False,
        "writes": False,
        "qa_application_action": "stage-and-accept-one-unposted-invoice",
        "may_reference_secrets": False,
        "token_scopes": [],
        "timeout_minutes": 20,
    }
    assert operation["repository_affecting_output"] is False
    assert operations["qa-workload-preflight"]["class_constraints"]["writes"] is False


def test_the_passing_receipt_is_accepted(reader, registry_and_docs):
    findings = adjudicate(reader, registry_and_docs, {}, {}, SAMPLE)
    assert not findings.errors



def test_managed_receipt_requires_zero_control_matches(reader, registry_and_docs):
    receipt = copy.deepcopy(SAMPLE)
    receipt["sign_in"] = "managed-sso"
    assert "schema" in reader.codes_of(adjudicate(reader, registry_and_docs, {}, {}, receipt).errors)

    receipt["client_control"] = {"company_id": "qa-control", "matched_count": 0}
    assert not adjudicate(reader, registry_and_docs, {}, {}, receipt).errors

    receipt["client_control"]["matched_count"] = 1
    assert "schema" in reader.codes_of(adjudicate(reader, registry_and_docs, {}, {}, receipt).errors)


@pytest.mark.parametrize(("section", "key", "value", "code"), [
    ("fixture", "issued_count", 2, "schema"),
    ("draft", "posted", True, "schema"),
    ("draft", "matched_count", 2, "schema"),
    ("pdf", "source", "ledgerlinc-preview", "schema"),
    ("pdf", "download_url", "https://example.invalid", "schema"),
    ("pdf", "downloaded_sha256", "b" * 64, "clearing-browser-pdf-hash-mismatch"),
])
def test_invalid_acceptance_evidence_is_refused(
    reader, registry_and_docs, section, key, value, code,
):
    receipt = copy.deepcopy(SAMPLE)
    receipt[section][key] = value
    findings = adjudicate(reader, registry_and_docs, {}, {}, receipt)
    assert code in reader.codes_of(findings.errors)


def test_preflight_cannot_declare_the_application_action(reader, registry_and_docs):
    registry = yaml.safe_load(REGISTRY_INSTANCE.read_text(encoding="utf-8"))
    preflight = next(entry for entry in registry["operations"]
                     if entry["operation_id"] == "qa-workload-preflight")
    preflight["class_constraints"]["qa_application_action"] = "stage-and-accept-one-unposted-invoice"
    findings = adjudicate(reader, registry_and_docs, {}, {}, registry)
    assert "schema" in reader.codes_of(findings.errors)

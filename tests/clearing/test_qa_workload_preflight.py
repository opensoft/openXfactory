"""The read-only QA operation stays on its admitted lane and returns bounded facts."""

from __future__ import annotations

import copy

import pytest
import yaml
from jsonschema import Draft202012Validator, FormatChecker

from conftest import FAMILY_DIR, REGISTRY_INSTANCE


SCHEMA = yaml.safe_load((FAMILY_DIR / "qa-workload-preflight-receipt.schema.yaml").read_text(encoding="utf-8"))
SAMPLE = yaml.safe_load((FAMILY_DIR / "examples" / "qa-workload-preflight-receipt.example.yaml").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def test_the_registered_qa_preflight_stays_on_the_existing_artifact_lane():
    registry = yaml.safe_load(REGISTRY_INSTANCE.read_text(encoding="utf-8"))
    operation = next(row for row in registry["operations"] if row["operation_id"] == "qa-workload-preflight")
    assert operation["lanes"] == [{
        "lane_key": "artifact",
        "runner_group": "xfactory-artifact-workers",
        "dispatch_label": "host-rider-cpc-brett01",
        "expected_runner": "xfactory-artifact-cpc-brett01",
    }]
    assert operation["class_constraints"] == {
        "checks_out_code": False,
        "writes": False,
        "may_reference_secrets": False,
        "token_scopes": [],
        "timeout_minutes": 5,
    }
    assert operation["repository_affecting_output"] is False


def test_a_receipt_can_record_valid_https_with_an_unavailable_browser():
    VALIDATOR.validate(SAMPLE)


@pytest.mark.parametrize(("key", "value"), [
    ("invoice_fixture_sent", True),
    ("job_id", ""),
    ("workload_digest", "sha256:unknown"),
    ("observed_at", "2026-12-04"),
    ("release_verdict", "qualified"),
    ("checks", {"private_dns": "failed", "trusted_https": "verified", "browser_session": "ready"}),
    ("checks", {"private_dns": "verified", "trusted_https": "verified", "browser_session": "undetermined"}),
])
def test_the_receipt_refuses_unbound_or_out_of_scope_claims(key, value):
    row = copy.deepcopy(SAMPLE)
    row[key] = value
    assert not VALIDATOR.is_valid(row)

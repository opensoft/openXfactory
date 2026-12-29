"""The neutral preflight receipt and its closed lane are independently pinned."""
from __future__ import annotations

import pytest
import yaml

from conftest import EXAMPLES, adjudicate


def test_entry_cannot_take_credentials_write_or_fall_back(entries) -> None:
    entry = entries["station-preflight"]
    assert entry["class_constraints"] == {
        "checks_out_code": False, "writes": False, "may_reference_secrets": False,
        "token_scopes": [], "timeout_minutes": 5,
    }
    assert entry["lanes"] == [{
        "lane_key": "qa-preflight", "runner_group": "openbenches-shadow-qa",
        "dispatch_label": "host-qa-station-pilot",
        "expected_runner": "xfactory-station-preflight-cpc",
    }]
    assert entry["worker_profile"] == "openbenches-shadow-qa"
    assert entry["output_schema_ref"] == "contracts/clearing/station-preflight-receipt.schema.yaml"
    assert entry["data_handling"] == "internal-governance"
    assert entry["repository_affecting_output"] is False


@pytest.mark.parametrize(("operation", "other"), [
    ("station-preflight", "readiness-diagnostic"),
    ("station-preflight", "deliberation"),
    ("readiness-diagnostic", "station-preflight"),
    ("deliberation", "station-preflight"),
])
def test_cross_lane_requests_are_refused(reader, registry_and_docs, entries,
                                        operation, other) -> None:
    lane = entries[other]["lanes"][0]
    request = {"kind": "xfactory_sealed_bundle_manifest", "operation": operation,
               "lane": {k: lane[k] for k in ("runner_group", "dispatch_label")}}
    findings = adjudicate(reader, registry_and_docs, entries, {}, request)
    assert "clearing-lane-not-permitted" in reader.codes_of(findings.errors)


@pytest.fixture
def receipt() -> dict:
    return yaml.safe_load(
        (EXAMPLES / "station-preflight-receipt.example.yaml").read_text(encoding="utf-8")
    )


def test_receipt_uses_the_canonical_schema(reader, registry_and_docs, entries, receipt) -> None:
    findings = adjudicate(reader, registry_and_docs, entries, {}, receipt)
    assert findings.errors == []


@pytest.mark.parametrize(("field", "value"), [
    ("wsl_started", True), ("wsl_started", "false"), ("changes_applied", 0),
    ("changes_applied", True), ("station_id", "station\n"),
    ("station_profile_sha256", "0" * 63 + "\n"),
    ("controller_revision", "f" * 39), ("correlation_id", "f" * 33),
    ("lane", "artifact"), ("operation", "deliberation"), ("verdict", True),
    ("release_eligible", False), ("stdout", "arbitrary text"),
])
def test_receipt_refuses_invalid_or_extra_fields(reader, registry_and_docs, entries,
                                                  receipt, field, value) -> None:
    receipt[field] = value
    findings = adjudicate(reader, registry_and_docs, entries, {}, receipt)
    assert "schema" in reader.codes_of(findings.errors)


def test_receipt_requires_the_independently_enrolled_profile_digest(reader, registry_and_docs,
                                                                   entries, receipt) -> None:
    del receipt["station_profile_sha256"]
    findings = adjudicate(reader, registry_and_docs, entries, {}, receipt)
    assert "schema" in reader.codes_of(findings.errors)

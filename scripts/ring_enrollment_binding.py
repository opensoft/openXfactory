"""Offline successor conformance checks. Never mint or accept a live credential."""

import json
from datetime import datetime, timezone
from pathlib import Path

from jsonschema import Draft202012Validator

CANDIDATE = (
    Path(__file__).resolve().parents[1]
    / "openspec/changes/add-ring-enrollment-binding/contracts/worker-enrollment"
)
_SCHEMA = json.loads((CANDIDATE / "binding.schema.json").read_text())
Draft202012Validator.check_schema(_SCHEMA)


def _closed(kind, record):
    definition = {"$defs": _SCHEMA["$defs"], "$ref": "#/$defs/" + kind}
    if not Draft202012Validator(definition).is_valid(record):
        raise ValueError("unsupported_binding")
    # Integral floats satisfy JSON Schema's integer type. Forbid them on the wire.
    for key in ("generation", "expected_generation", "expires"):
        if key in record and type(record[key]) is not int:
            raise ValueError("invalid_counter")
    workers = record["workers"]
    if len({item["worker"] for item in workers}) != len(workers):
        raise ValueError("worker_conflict")


def check_request(request):
    _closed("request", request)


def bindings(lease, *, authority, now):
    """Compare a candidate lease with independent, current broker facts."""
    _closed("lease", lease)
    if type(now) is not int or now < 0 or authority.get("verified") is not True:
        raise ValueError("unverified")
    if authority.get("active") is not True:
        raise ValueError("revoked")
    for key in (
        "principal",
        "installation",
        "host",
        "approval",
        "policy",
        "generation",
    ):
        if authority.get(key) != lease[key]:
            raise ValueError("scope_mismatch")
    expiry = lease["expires"]
    if (
        type(authority.get("deadline")) is not int
        or not now < expiry <= authority["deadline"]
        or expiry > 253402300799
    ):
        raise ValueError("expired")
    if type(authority["generation"]) is not int or not isinstance(
        authority.get("workers"), list
    ):
        raise ValueError("invalid_authority")
    if any(row not in authority["workers"] for row in lease["workers"]):
        raise ValueError("scope_mismatch")
    until = datetime.fromtimestamp(expiry, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return [
        {
            "kind": "binding",
            "schema_version": "candidate.1",
            "installation": lease["installation"],
            "worker": worker["worker"],
            "profile": "successor",
            "rings": [worker["ring"]],
            "expires": until,
        }
        for worker in lease["workers"]
    ]

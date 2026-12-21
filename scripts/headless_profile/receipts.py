"""Fixture-only records. The job retains the scope independently of the submitted report."""

import hashlib
import json
import re
import secrets

from .cases import (
    access,
    admission,
    evidence,
    ingress,
    restore,
    retirement,
    schedule,
    takeover,
    versions,
)
from .document import DATA, parse, require
from .driver import MODELS

MODULES = (access, schedule, admission, takeover, restore, evidence, ingress, versions, retirement)


def digest(value):
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def valid(value):
    return type(value) is str and bool(re.fullmatch("[0-9a-f]{64}", value))


def expected():
    index = parse((DATA / "cases.json").read_bytes())["cases"]
    required = {c["id"] for c in index if c["id"][0] in "AHC"}
    labels = {}
    for module in MODULES:
        require(module.EXPECTED.keys() == module.SCENARIOS.keys(), "missing-required-check")
        for case, names in module.EXPECTED.items():
            require(case not in labels and names and len(names) == len(set(names)), "invalid-case")
            labels[case] = list(names)
    require(labels.keys() == required and len(required) == 53, "case-index")
    return labels


def scope(model, seed):
    require(model in MODELS and type(seed) is int and 0 <= seed < 2**31, "fixture-scope")
    inventory = access.inventory()
    return dict(
        schema_version=1,
        kind="isolated-scope",
        run=secrets.token_hex(32),
        model=model,
        seed=seed,
        environment="ci",
        owner="synthetic-owner",
        approved=True,
        inventory=access.profile()["inventory"],
        revision=inventory["revision"],
        profile=digest(access.profile()),
        tuple=digest(access.profile()["compatibility"]),
        release=access.profile()["release"]["manifest"],
        cases=digest(expected()),
        callers=[c["name"] for c in inventory["callers"]],
    )


def row(case, checks, challenge, submissions, effects):
    return dict(
        case=case,
        expected=list(checks),
        assertions=len(checks),
        challenge=challenge,
        setup=1,
        execution=1,
        teardown=1,
        submissions=submissions,
        effects=effects,
        outcome="pass",
    )


def report(request, rows, controls, parity):
    metadata = {k: v for k, v in request.items() if k not in ("kind", "report")}
    return dict(
        metadata,
        kind="isolated-report",
        evidence="fixture-only",
        receipts=rows,
        controls=controls,
        parity=parity,
        cleanup="verified",
        gaps=[],
        rollback="original-fixture",
        reversal="verified",
        redaction="references-only",
    )


def seal(request, report):
    return request | {"report": digest(report)}


def verify(request, result):
    require(isinstance(request, dict) and isinstance(result, dict), "invalid-report")
    model, seed = request.get("model"), request.get("seed")
    trusted = scope(model, seed)
    trusted["run"] = request.get("run")
    require(valid(trusted["run"]) and result.get("run") == trusted["run"], "replayed-evidence")
    require(digest(request) == digest(seal(trusted, result)), "untrusted-scope-or-edited-report")
    rows = result.get("receipts")
    controls = result.get("controls")
    require(
        type(rows) is list and type(controls) is dict and valid(result.get("parity")),
        "missing-report",
    )
    require(
        digest(result) == digest(report(trusted, rows, controls, result["parity"])),
        "scope-escalation",
    )
    require(set(controls) == {"positive", "negative"}, "control-coverage")
    for name, count in [("positive", 1), ("negative", 2)]:
        actual = controls[name]
        require(type(actual) is dict and valid(actual.get("reference")), "control-reference")
        control = dict(reference=actual["reference"], submissions=count, effects=count)
        if count == 2:
            control["finding"] = "duplicate-execution"
        require(digest(actual) == digest(control), "invalid-control")
    challenges = {v["reference"] for v in controls.values()}
    require(len(challenges) == 2, "replayed-control")
    remaining = expected()
    for item in rows:
        require(type(item) is dict and type(item.get("case")) is str, "invalid-item")
        case = item["case"]
        labels = remaining.pop(case, None)
        require(labels and item.get("outcome") == "pass", "skipped-or-duplicate")
        challenge = item.get("challenge")
        require(
            valid(challenge) and challenge not in challenges and challenge != "0" * 64,
            "replayed-case",
        )
        challenges.add(challenge)
        counts = item.get("submissions"), item.get("effects")
        require(
            all(type(v) is int and v >= 0 for v in counts) and counts[0] >= counts[1],
            "invalid-counts",
        )
        require(
            digest(item) == digest(row(case, labels, challenge, *counts)), "incomplete-assertions"
        )
    require(not remaining, "missing-required-check")
    return dict(
        status="pass",
        scope="fixture-only",
        cases=len(rows),
        seed=seed,
        hosted="unverified",
        managed="unverified",
        real_data="unverified",
    )

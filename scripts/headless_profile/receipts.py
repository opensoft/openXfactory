"""Fixture-only records. The job retains the scope independently of the submitted report."""

import hashlib
import os
from pathlib import Path
import tempfile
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
from .driver import MODELS, reference
from . import equivalence as eq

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


# Expected totals are independent of the provider observer and fixture.
# Cases outside this map are read, refusal or pending-only checks.
COUNTS = {
    **{
        key: (1, 1)
        for key in (
            "A07",
            "H01",
            "H02",
            "H05",
            "H06",
            "H08",
            "H10",
            "H11",
            "H12",
            "H13",
            "H14",
            "H15",
            "H16",
            "H17",
            "H19",
            "H22",
            "H23",
            "H24",
            "C03",
            "C06",
            "C11",
        )
    },
    "H04": (3, 3),
    "H18": (2, 1),
    "H20": (6, 3),
    "C04": (6, 6),
}


def expected_counts(case):
    return COUNTS.get(case, (0, 0))


def challenge(run, case):
    return reference(run + "-" + case)


def parity_digest(seed):
    return digest({key: expected for key, (_, expected) in eq.schedule(seed).items()})


def sources(declaration):
    return dict(
        profile=digest(declaration),
        release=declaration["release"]["manifest"],
        release_commit=declaration["release"]["commit"],
        release_tag=declaration["release"]["tag"],
        pilot=declaration["pilot"]["manifest"],
        pilot_commit=declaration["pilot"]["commit"],
    )


def scope(model, seed, declaration=None):
    require(model in MODELS and type(seed) is int and 0 <= seed < 2**31, "fixture-scope")
    inventory = access.inventory()
    declaration = access.profile() if declaration is None else declaration
    require("offline" in declaration["environments"], "unapproved-environment")
    return dict(
        schema_version=1,
        kind="isolated-scope",
        run=secrets.token_hex(32),
        model=model,
        seed=seed,
        environment="offline",
        owner="synthetic-owner",
        approved=True,
        inventory=access.profile()["inventory"],
        revision=inventory["revision"],
        **sources(declaration),
        tuple=digest(access.profile()["compatibility"]),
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


def verify(request, result, declaration=None):
    require(isinstance(request, dict) and isinstance(result, dict), "invalid-report")
    model, seed = request.get("model"), request.get("seed")
    trusted = scope(model, seed, declaration)
    if declaration is None:
        for key in sources(access.profile()):
            trusted[key] = request.get(key)
        require(
            all(valid(trusted[k]) for k in ("profile", "pilot", "release"))
            and all(
                isinstance(trusted[k], str) and re.fullmatch("[0-9a-f]{40}", trusted[k])
                for k in ("pilot_commit", "release_commit")
            )
            and isinstance(trusted["release_tag"], str)
            and re.fullmatch(r"[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4}", trusted["release_tag"]),
            "invalid-source",
        )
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
    require(result["parity"] == parity_digest(seed), "language-evidence")
    require(set(controls) == {"positive", "negative"}, "control-coverage")
    for name, count in [("positive", 1), ("negative", 2)]:
        actual = controls[name]
        require(type(actual) is dict and valid(actual.get("reference")), "control-reference")
        require(
            actual["reference"] == reference(challenge(trusted["run"], name)), "replayed-control"
        )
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
        observed = item.get("challenge")
        require(observed == reference(challenge(trusted["run"], case)), "replayed-case")
        require(
            valid(observed) and observed not in challenges,
            "replayed-case",
        )
        challenges.add(observed)
        counts = item.get("submissions"), item.get("effects")
        require(
            all(type(v) is int and v >= 0 for v in counts) and counts == expected_counts(case),
            "invalid-counts",
        )
        require(
            digest(item) == digest(row(case, labels, observed, *counts)), "incomplete-assertions"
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


def registry(run):
    """A job-controlled directory, independent of the submitted report's location."""
    require(valid(run), "invalid-run")
    root = Path(os.environ.get("HEADLESS_JOB_ROOT", tempfile.gettempdir())) / (
        "headless-receipts-" + str(os.getuid())
    )
    root.mkdir(mode=0o700, exist_ok=True)
    require(
        not root.is_symlink()
        and root.stat().st_uid == os.getuid()
        and root.stat().st_mode & 0o077 == 0,
        "untrusted-registry",
    )
    return root / run


def issue(scope):
    # Only the trusted driver issues the digest after execution and verified teardown.
    with registry(scope["run"]).open("x") as ticket:
        ticket.write(digest(scope))


def consume(scope, report, declaration=None):
    result = verify(scope, report, declaration)
    path = registry(scope["run"])
    try:
        require(not path.is_symlink() and path.read_text() == digest(scope), "replayed-evidence")
        path.unlink()
    except FileNotFoundError:
        require(False, "replayed-evidence")
    return result

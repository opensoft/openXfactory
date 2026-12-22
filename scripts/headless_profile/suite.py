"""Run the fixture edition, keeping all control decisions in the trusted job."""

import argparse
import json
from pathlib import Path
import secrets
import subprocess

from . import receipts as records, equivalence as eq
from .document import DATA, Finding, load_pair, parse, require
from .driver import configuration, controls, isolated, reference, FIXTURES
from .validation import validate


def compare_languages(seed):
    cases = eq.schedule(seed)
    return eq.compare(seed, cases, eq.exercise(cases))["digest"]


def qualify(model, defect, seed, declaration):
    request = records.scope(model, seed, declaration)
    with isolated(model, defect, seed) as lane:
        lane.probe()
        expected = {r["path"] for c in records.access.inventory()["callers"] for r in c["requests"]}
        require(set(lane.call("/v1/discover")["paths"]) == expected, "missing-required-check")
    proof = controls(seed, run=request["run"])
    program = [(case, module) for module in records.MODULES for case in module.SCENARIOS]
    expected = records.expected()
    require(len(program) == len(expected), "missing-required-check")
    # Only the case order is replayable. Each run has an independent secret challenge.
    program.sort(key=lambda entry: reference(f"{seed}:{entry[0]}"))
    rows = []
    for case, module in program:
        with isolated(model, defect, seed) as lane:
            lane.challenge = records.challenge(request["run"], case)
            module.run(lane, case)
            require(lane.checks == expected[case], "skipped-assertion " + case)
            for event in lane.provider.attempts + lane.provider.effects:
                require(event["challenge"] == lane.challenge, "replayed-evidence")
            counts = lane.provider.count()
            identities = {(e["ref"], e["handle"]) for e in lane.provider.effects}
            require(
                len(identities) == counts[1]
                and len({x[0] for x in identities}) == counts[1]
                and len({x[1] for x in identities}) == counts[1],
                "duplicate-execution",
            )
            require(counts == records.expected_counts(case), "invalid-counts " + case)
            opaque = reference(lane.challenge)
        rows.append(records.row(case, lane.checks, opaque, *counts))
    report = records.report(request, rows, proof, compare_languages(seed))
    scope = records.seal(request, report)
    result = records.verify(scope, report, declaration)
    return scope, report, result


def inputs(args):
    require(not args.target.is_symlink() and not args.domain.is_symlink(), "unapproved-target")
    config = configuration(parse(args.target.read_bytes()))
    if args.domain.resolve() == (FIXTURES / "fixtures/isolated").resolve():
        inventory = DATA / "examples/durable-inventory.json"
    else:
        inventory = args.domain / "headless/inventory.json"
        require(
            not inventory.is_symlink()
            and inventory.resolve().is_relative_to(args.domain.resolve()),
            "invalid-inventory",
        )
    declaration, inv = load_pair(args.declaration, inventory)
    validate(declaration, inv)
    # No arbitrary process, URI, caller code or domain-supplied verdict enters this lane.
    require(
        inv == records.access.inventory() and declaration["source"] == "pilot", "unsupported-scope"
    )
    published = records.access.profile()
    fields = set(published) - {"pilot", "release"}
    require(all(published[k] == declaration[k] for k in fields), "unsupported-binding")
    return config, declaration


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for key in ("domain", "declaration", "target", "output"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()
    seed = secrets.randbits(31) if args.seed is None else args.seed
    try:
        config, declaration = inputs(args)
        args.output.mkdir(mode=0o700, exist_ok=False)
        scope, report, result = qualify(config["model"], config["defect"], seed, declaration)
        for name, payload in (("scope", scope), ("report", report)):
            with (args.output / (name + ".json")).open("x") as stream:
                json.dump(payload, stream, sort_keys=True)
        records.issue(scope)
        print(json.dumps(result | {"run": scope["run"]}))
        return 0
    except Finding as failure:
        print(json.dumps(dict(status="fail", reason=str(failure), seed=seed)))
        return 1
    except (ValueError, OSError, RuntimeError, subprocess.SubprocessError, ImportError):
        print(json.dumps(dict(status="blocked", reason="invalid-or-unavailable-lane", seed=seed)))
        return 2

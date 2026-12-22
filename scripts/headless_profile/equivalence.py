"""Independent conformance oracle for pure decisions. Never imported by either interpreter."""

import hashlib
import json
import random
import secrets
import shutil
import subprocess
import sys
from pathlib import Path

from .document import DATA, Finding, parse, require

PINS = {
    "tracking": "8929a59515e1d384aa9c05cbaddabd79831f666e919732b38d4c68a9b3b3826b",
    "worker": "add89392cba7d59326e868578087d76a291414a9506b52478dd475b7a6e4aa0a",
    "tracking-vectors": "b09fe8e637bb2ba57b2dff10dd6ce9810205d5cb7d04d4f0542d88f2f893d881",
    "worker-vectors": "614bea6b5eefb7dd6590cfefa53c53b13d3de084aa6c284ea6350d3da68db646",
}
ROOT = Path(__file__).resolve().parents[2]
COMMANDS = {
    "python": [sys.executable, "-m", "scripts.headless_profile.evaluate"],
    "node": ["node", "scripts/headless_profile/evaluate.mjs"],
}


def overlay(policy, ceiling):
    required = {
        "human_only",
        "verified_completion",
        "current_authority",
        "retain_unsettled",
        "safe_replay",
    }
    require(
        policy.keys() == required | {"max_attempts"}
        and all(policy[key] is True for key in required)
        and type(policy["max_attempts"]) is int
        and 0 < policy["max_attempts"] <= ceiling,
        "weaker-overlay",
    )


def faults(seed):
    """Generate boundary pairs and takeover orderings from independent invariants."""
    rng = random.Random(seed)
    for i in range(8):
        delay = rng.randint(1, 10000)
        budget = rng.randint(delay + 1, 1000000)
        at = dict(delay=delay, max_delay=delay, budget=budget, elapsed=budget - delay)
        yield i, "last-poll", "tracking", at, "poll:original-handle"
        yield i, "too-late", "tracking", at | dict(elapsed=budget - delay + 1), "stop:budget"
        yield i, "reload", "tracking", at | dict(
            status="lost-ack", handle=False
        ), "retry:original-key"
        yield i, "changed", "tracking", at | dict(
            intent=rng.choice(["purpose", "revision", "subject", "selection"])
        ), "refuse:conflict"
        gen = rng.randint(5, 1000000)
        seq = rng.randint(2, 1000000)
        prior = dict(
            current=gen,
            generation=gen,
            ceiling=gen - 1,
            restore=True,
            provider_fence=True,
            fenced_all=True,
            observation="absent",
            fence_seq=seq,
            read_seq=seq + 1,
            inflight_covered=True,
        )
        yield i, "before", "worker", prior | dict(
            observation="accepted"
        ), "reconcile:original-reference"
        yield i, "after", "worker", prior, "send:fenced"
        yield i, "inflight", "worker", prior | dict(inflight_covered=False), "suspend:uncertain"
        yield i, "stale", "worker", prior | dict(generation=gen - 1), "stop:stale-generation"
        dedup = dict(horizon=seq, dedup=True, dedup_all=True)
        yield i, "expires", "worker", dedup | dict(valid_through=seq - 1), "suspend:uncertain"
        yield i, "covered", "worker", dedup | dict(valid_through=seq), "send:deduplicated"


def schedule(seed, data=DATA):
    docs, cases = {}, {}
    for key, digest in PINS.items():
        raw = (data / (key + ".json")).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == digest, "digest " + key)
        # Invalid vectors intentionally include integers outside the wire domain.
        docs[key] = json.loads(raw)

    def add(key, name, patch, result):
        require(key not in cases, "duplicate-vector")
        policy = docs[name]["policy"]
        fields = docs[name + "-vectors"]["base"] | patch
        header = dict(table=name, edition=1, digest=PINS[name])
        req = dict(
            header,
            state={k: v for k, v in fields.items() if k not in policy},
            policy={k: fields[k] for k in policy},
        )
        expected = None
        if result:
            decision, reason = result.split(":")
            delay = fields["delay"] if decision in ("retry", "poll") else 0
            expected = dict(header, decision=decision, reason=reason, delay=delay, effects=0)
        cases[key] = req, expected

    for name in ("tracking", "worker"):
        for case in docs[name + "-vectors"]["cases"]:
            add(name + "-" + case["id"], name, case["patch"], case["expected"])
    for i, label, name, patch, result in faults(seed):
        add(f"seed-{i}-{label}", name, patch, result)
    return cases


def exercise(cases, commands=None):
    commands = COMMANDS if commands is None else commands
    require(
        commands.keys() == COMMANDS.keys()
        and all(shutil.which(args[0]) for args in commands.values()),
        "missing-interpreter",
    )
    observations = {}
    for language, command in commands.items():
        results = {}
        for key, (req, expected) in cases.items():
            p = subprocess.run(
                command, input=json.dumps(req).encode(), cwd=ROOT, capture_output=True, timeout=30
            )
            require(p.returncode == (2 if expected is None else 0), "exit " + language + " " + key)
            if expected is None:
                require(not p.stdout and p.stderr.startswith(b"invalid request"), "invalid-refusal")
                results[key] = None
            else:
                results[key] = parse(p.stdout)
        observations[language] = results
    return observations


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def compare(seed, cases, observations):
    require(canonical(cases) == canonical(schedule(seed)), "incomplete-schedule")
    require(observations.keys() == COMMANDS.keys(), "language-coverage")
    for language, results in observations.items():
        require(results.keys() == cases.keys(), "case-coverage")
        for key, (_, expected) in cases.items():
            if canonical(results[key]) != canonical(expected):
                raise Finding(f"mismatch seed={seed} {language} {key}")
    require(canonical(observations["python"]) == canonical(observations["node"]), "divergence")
    generated = sum(k.startswith("seed-") for k in cases)
    return dict(
        seed=seed,
        languages=sorted(observations),
        generated=generated,
        pinned=len(cases) - generated,
        digest=hashlib.sha256(canonical(observations["python"]).encode()).hexdigest(),
    )


if __name__ == "__main__":
    seed = secrets.randbits(31)
    print(f"seed={seed}", file=sys.stderr, flush=True)
    cases = schedule(seed)
    print(canonical(compare(seed, cases, exercise(cases))))

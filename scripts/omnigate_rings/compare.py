"""Compare per-step observables and disclose only the first divergent path."""

import json
import subprocess
from pathlib import Path

from .corpus import collect
from .loader import Invalid, check, loads
from .reader import run

NODE = Path(__file__).resolve().parents[2] / "tests/omnigate_rings/independent/read.mjs"


class Difference(Exception):
    pass


def independent(data):
    try:
        result = subprocess.run(
            ["node", str(NODE)],
            input=json.dumps(data).encode(),
            capture_output=True,
            timeout=12,
            check=True,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise Invalid("independent reader unavailable") from exc
    return check("report", loads(result.stdout))


def equal(left, right, path):
    if type(left) != type(right):
        raise Difference(path + " type")
    if isinstance(left, dict):
        if left.keys() != right.keys():
            raise Difference(path + " fields")
        for key in sorted(left):
            equal(left[key], right[key], path + "." + key)
    elif isinstance(left, list):
        if len(left) != len(right):
            raise Difference(path + " count")
        for n, (a, b) in enumerate(zip(left, right), 1):
            equal(a, b, f"{path}[{n}]")
    elif left != right:
        raise Difference(path + " mismatch")


def compare(expected, actual):
    equal(
        dict(expected, kind="report"),
        actual,
        expected["case"] + "/" + expected["variant"],
    )


def evaluate(case=None, both=True):
    families = set()
    variants = steps = 0
    for data, expected in collect(case):
        compare(expected, run(data))
        if both:
            compare(expected, independent(data))
        families.add(data["case"])
        variants += 1
        steps += len(expected["steps"])
    if not families or (not case and len(families) != 40):
        raise Difference("coverage mismatch")
    return {
        "families": len(families),
        "variants": variants,
        "steps": steps,
        "readers": 2 if both else 1,
        "differences": 0,
    }

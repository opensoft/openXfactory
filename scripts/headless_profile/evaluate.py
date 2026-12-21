"""Standalone decision interpreter. Install with just the requested table."""

import hashlib
import json
import re
import sys
from pathlib import Path

ACTIONS = {
    "tracking": {"poll", "retry", "stop", "refuse", "reconcile"},
    "worker": {"stop", "reconcile", "send", "suspend", "request", "verify", "resolve"},
}


def ensure(ok):
    if not ok:
        raise ValueError("invalid")


def decode(raw):
    def pairs(items):
        result = dict(items)
        ensure(len(items) == len(result))
        return result

    def integer(token):
        ensure(token.isdecimal())
        value = int(token)
        ensure(value <= 2147483647)
        return value

    return json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=pairs,
        parse_int=integer,
        parse_float=integer,
        parse_constant=integer,
    )


def accepts(spec, value):
    if spec == "bool":
        return type(value) is bool
    if spec in ("nat", "positive"):
        return type(value) is int and int(spec == "positive") <= value <= 2147483647
    return isinstance(spec, list) and isinstance(value, str) and value in spec


def verify(table, name):
    ensure(set(table) == {"schema_version", "kind", "table", "edition", "state", "policy", "nodes"})
    ensure(table["kind"] == "decision-table" and table["table"] == name)
    for k in ("edition", "schema_version"):
        ensure(type(table[k]) is int and table[k] == 1)
    types = table["state"] | table["policy"]
    ensure(len(types) == len(table["state"]) + len(table["policy"]))
    for t in types.values():
        ensure(
            t in ("bool", "positive", "nat")
            or (
                isinstance(t, list)
                and t
                and all(type(s) is str for s in t)
                and len(t) == len(set(t))
            )
        )
    nodes, visited, stack, predicates = table["nodes"], set(), set(), set()

    def visit(key):
        if ":" in key:
            action, reason = key.split(":")
            ensure(action in ACTIONS[name] and re.fullmatch("[a-z][a-z-]*", reason))
            return
        ensure(key not in stack)
        if key in visited:
            return
        stack.add(key)
        row = nodes[key]
        ensure(type(row) is list and len(row) == 5)
        field, op, rhs, yes, no = row
        signature = json.dumps(row)
        ensure(signature not in predicates and yes != no)
        predicates.add(signature)
        spec = types[field]
        if op == "eq":
            if isinstance(rhs, str) and rhs.startswith("$"):
                ensure(types[rhs[1:]] == spec)
            else:
                ensure(accepts(spec, rhs))
        else:
            ensure(spec in ("positive", "nat"))
            if op == "fits":
                ensure(isinstance(rhs, list) and len(rhs) == 2)
                operands = rhs
            else:
                ensure(op in ("lt", "le") and rhs.startswith("$"))
                operands = [rhs[1:]]
            ensure(all(types[o] in ("positive", "nat") for o in operands))
        for target in (yes, no):
            visit(target)
        stack.remove(key)
        visited.add(key)

    visit("access")
    ensure(visited == nodes.keys())


def matches(row, values):
    field, op, right = row[:3]
    left = values[field]
    if op == "fits":
        return left + values[right[0]] <= values[right[1]]
    if isinstance(right, str) and right.startswith("$"):
        right = values[right[1:]]
    if op == "eq":
        return left == right
    return left < right if op == "lt" else left <= right


def decide(req):
    ensure(set(req) == {"table", "edition", "digest", "state", "policy"})
    name = req["table"]
    ensure(name in ACTIONS and type(req["edition"]) is int and req["edition"] == 1)
    raw = Path(__file__).with_name("data").joinpath(name + ".json").read_bytes()
    ensure(req["digest"] == hashlib.sha256(raw).hexdigest())
    try:
        table = decode(raw)
        verify(table, name)
    except (KeyError, AttributeError, TypeError, ValueError, RecursionError) as exc:
        raise RuntimeError("table") from exc
    for group in ("state", "policy"):
        ensure(type(req[group]) is dict and req[group].keys() == table[group].keys())
        for field, spec in table[group].items():
            ensure(accepts(spec, req[group][field]))
    values = req["state"] | req["policy"]
    cursor = "access"
    while cursor in table["nodes"]:
        row = table["nodes"][cursor]
        cursor = row[3 if matches(row, values) else 4]
    action, reason = cursor.split(":")
    delay = values["delay"] if action in ("poll", "retry") else 0
    if delay and not (
        delay <= values["max_delay"] and delay + values["elapsed"] <= values["budget"]
    ):
        raise RuntimeError("delay")
    return dict(
        table=name,
        edition=1,
        digest=req["digest"],
        decision=action,
        reason=reason,
        delay=delay,
        effects=0,
    )


def main():
    try:
        ensure(len(sys.argv) == 1)
        print(json.dumps(decide(decode(sys.stdin.buffer.read()))))
        return 0
    except RuntimeError:
        print("invalid table", file=sys.stderr)
        return 1
    except (OSError, KeyError, TypeError, ValueError, AttributeError):
        print("invalid request or missing table", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

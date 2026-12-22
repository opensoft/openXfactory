"""Closed, local schemas. No caller-controlled references or remote resolution."""

import hashlib
import json
from pathlib import Path

DATA = Path(__file__).with_name("data")


class Finding(ValueError):
    """Only controlled reason codes may cross the command boundary."""


def require(condition, reason):
    if not condition:
        raise Finding(reason)


def _pairs(items):
    result = dict(items)
    require(len(result) == len(items), "duplicate-field")
    return result


def _integer(token):
    value = int(token)
    require(0 <= value <= 2147483647 and token != "-0", "integer-range")
    return value


def _reject(token):
    raise Finding("unsupported-number")


def parse(raw):
    return json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=_pairs,
        parse_int=_integer,
        parse_float=_reject,
        parse_constant=_reject,
    )


def check(name, record):
    from jsonschema import Draft202012Validator

    schema = parse((DATA / (name + ".schema.json")).read_bytes())
    require(Draft202012Validator(schema).is_valid(record), "invalid-" + name)


def load_pair(declaration_path, inventory_path):
    raw = inventory_path.read_bytes()
    inventory = parse(raw)
    declaration = parse(declaration_path.read_bytes())
    check("inventory", inventory)
    check("declaration", declaration)
    require(hashlib.sha256(raw).hexdigest() == declaration["inventory"], "inventory-digest")
    require(
        declaration["domain"] == inventory["domain"] and inventory["stage"] == "pilot",
        "inventory-scope",
    )
    extensions = declaration["extensions"]
    require(len({e["name"] for e in extensions}) == len(extensions), "extension-name")
    for ext in extensions:
        expected = {"reference": str, "count": int}[ext["type"]]
        require(type(ext["value"]) is expected, "extension-type")
    return declaration, inventory

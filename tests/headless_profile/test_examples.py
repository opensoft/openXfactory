from jsonschema import Draft202012Validator

import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "scripts/headless_profile/data"
EX = DATA / "examples"


def sample(name):
    return json.loads((EX / (name + ".json")).read_text())


@pytest.mark.parametrize(
    "name",
    ["durable", "read-only", "wrong-version", "unmapped-route", "unknown-role", "malformed-input"],
)
def test_examples(name):
    mode = "read-only" if name == "read-only" else "durable"
    inventory = sample(mode + "-inventory")
    Draft202012Validator(json.loads((DATA / "inventory.schema.json").read_text())).validate(
        inventory
    )
    declaration = sample(mode)
    if mode != name:
        change = sample(name)
        assert change["kind"] == "negative-example" and change["schema_version"] == 1
        declaration["bindings"][0].update(change["patch"])
    check = Draft202012Validator(json.loads((DATA / "declaration.schema.json").read_text()))
    assert check.is_valid(declaration) == (name in {"durable", "read-only", "unmapped-route"})
    routes = {p["path"] for b in declaration["bindings"] for p in b["paths"]}
    shipped = {r["path"] for c in inventory["callers"] for r in c["requests"]}
    assert (routes == shipped) == (name != "unmapped-route")

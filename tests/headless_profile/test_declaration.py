import json
from pathlib import Path

from jsonschema import Draft202012Validator

DATA = Path(__file__).resolve().parents[2] / "scripts/headless_profile/data"


def validator():
    schema = json.loads((DATA / "declaration.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def test_closed_declaration_and_binding():
    check = validator()
    fields = check.schema["properties"]
    assert {
        "scope",
        "release",
        "inventory",
        "approval",
        "overlay",
        "compatibility",
        "versions",
        "openapi",
        "controls",
        "withdrawals",
    } <= set(check.schema["required"])
    binding = Draft202012Validator(fields["bindings"]["items"])
    data = dict(
        id="read",
        version="1.0.0",
        role="list",
        service="one",
        audience="a",
        target="item",
        independent=True,
        precondition="current",
        limit=10,
        input="reference",
        example="value",
        retry=dict(attempts=3, delay=2, budget=6),
        paths=[dict(path="/items", transport="http")],
        codes=["ok"],
    )
    binding.validate(data)
    for bad in [
        dict(role="other"),
        dict(limit=0),
        dict(independent=False),
        dict(paths=[]),
        dict(retry={}),
        dict(extension=1),
        dict(version="latest"),
    ]:
        assert not binding.is_valid(data | bad)
    extension = Draft202012Validator(fields["extensions"]["items"])
    assert not extension.is_valid(dict(name="anything", value={"secret": 1}))
    assert not check.is_valid({})

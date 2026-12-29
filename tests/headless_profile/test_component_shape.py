import json
from pathlib import Path

from jsonschema import Draft202012Validator

DATA = Path(__file__).resolve().parents[2] / "scripts/headless_profile/data"


def validator():
    schema = json.loads((DATA / "components.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def test_closed_components_exclude_outer_pin():
    check = validator()
    member = dict(
        path="scripts/headless_profile/evaluate.py", artifact="interpreter", sha256="0" * 64
    )
    data = dict(
        schema_version=1,
        kind="components",
        edition=1,
        versions=["1.0.0"],
        withdrawal_source="registry",
        files=[member],
        interfaces=[dict(name="tracker", inputs=["state"], outputs=["decision"], vectors=["v"])],
    )
    check.validate(data)
    for bad in [
        dict(files=[]),
        dict(files=[member, member]),
        dict(commit="a" * 40),
        dict(manifest="a" * 64),
        dict(versions=["*"]),
        dict(files=[dict(member, artifact="other")]),
        dict(files=[dict(member, path="../escape")]),
        dict(withdrawal_source=None),
    ]:
        assert not check.is_valid(data | bad)

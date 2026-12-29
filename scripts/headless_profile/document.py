"""Use xMesh's strict document reader and keep factory-only schemas local."""

from pathlib import Path

if __package__ == "headless_profile":
    from factory_components import load
else:
    from ..factory_components import load

load("openxmesh")
from openxmesh import document
from openxmesh.document import Finding, load_pair, parse, require

DATA = Path(__file__).with_name("data")
__all__ = ["DATA", "Finding", "check", "load_pair", "parse", "require"]


def check(name, record):
    if name in ("declaration", "inventory"):
        return document.check(name, record)
    from jsonschema import Draft202012Validator

    require(name in ("components", "compatibility", "report", "recovery"), "unknown-schema")
    schema = parse((DATA / (name + ".schema.json")).read_bytes())
    require(Draft202012Validator(schema).is_valid(record), "invalid-" + name)

"""Strict JSON and a closed local registry with no network resolver."""

import json
from functools import lru_cache
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

DATA = Path(__file__).parent / "data"
MAX = 2**53 - 1


class Invalid(ValueError):
    pass


def reject(*_):
    raise Invalid("unsupported JSON value")


def unique(pairs):
    if len(pairs) != len(dict(pairs)):
        reject()
    return dict(pairs)


def integer(raw):
    n = int(raw)
    if abs(n) > MAX:
        reject()
    return n


def loads(raw):
    try:
        return json.loads(
            raw,
            parse_int=integer,
            parse_constant=reject,
            parse_float=reject,
            object_pairs_hook=unique,
        )
    except (ValueError, RecursionError) as exc:
        raise Invalid("invalid JSON") from exc


def read(root, name):
    p = Path(name)
    if p.is_absolute() or ".." in p.parts:
        reject()
    file = root / p
    if file.resolve() != root.resolve() / p or not file.is_file():
        reject()
    return file.read_bytes()


@lru_cache(maxsize=1)
def schemas():
    root = DATA / "schemas"
    docs = {p.stem: loads(read(root, p.name)) for p in root.glob("*.json")}
    registry = Registry()
    for key, doc in docs.items():
        if doc["$id"] != "urn:omni:" + key:
            reject()
        Draft202012Validator.check_schema(doc)
        registry = registry.with_resource(doc["$id"], Resource.from_contents(doc))
    return {
        key: Draft202012Validator(
            doc, registry=registry, format_checker=FormatChecker()
        )
        for key, doc in docs.items()
    }


def check(name, value):
    validator = schemas().get(name)
    if not validator or not validator.is_valid(value):
        raise Invalid("invalid " + name)
    return value

"""Inventory integrity, coverage and local reference boundaries."""

from hashlib import sha256

from .loader import DATA, Invalid, check, loads, read


def inventory(rows):
    coverage = loads(read(DATA, "coverage.json"))
    meta = {row["id"]: row for row in coverage["families"]}
    if len(meta) != 40 or len(coverage["families"]) != 40:
        raise Invalid("coverage")
    seen = set()
    paths = set()
    for row in rows:
        family = row["case"]
        key = (family, row["variant"])
        if family not in meta or key in seen:
            raise Invalid("case ID")
        seen.add(key)
        if any(
            row[k] != meta[family][k]
            for k in ("story", "owner", "requirement", "evidence")
        ):
            raise Invalid("traceability")
        for k in ("input", "expected"):
            if row[k] != family + "/" + key[1] + "." + k + ".json":
                raise Invalid("case path")
            paths.add(row[k])
    if not all((i, v) in seen for i in meta for v in ("permit", "constrain")):
        raise Invalid("coverage")
    actual = {
        p.relative_to(DATA / "cases").as_posix()
        for p in (DATA / "cases").rglob("*")
        if p.is_file()
    }
    if actual != paths | {"index.json"}:
        raise Invalid("inventory")


def collect(case=None, *, rows=None):
    if rows is None:
        rows = check("index", loads(read(DATA, "cases/index.json")))["cases"]
    inventory(rows)
    for row in rows:
        if case and row["case"] != case:
            continue
        pair = []
        for k in ("input", "expected"):
            data = read(DATA, "cases/" + row[k])
            if sha256(data).hexdigest() != row[k + "_sha256"]:
                raise Invalid("digest")
            doc = check(k, loads(data))
            if any(doc[i] != row[i] for i in ("case", "variant")):
                raise Invalid("variant")
            pair.append(doc)
        sample, expect = pair
        if len(sample["events"]) != len(expect["steps"]):
            raise Invalid("step count")
        offsets = sample["initial"]["offsets"]
        if [v[0] for v in offsets] != sorted({v[0] for v in offsets}):
            raise Invalid("offset order")
        yield sample, expect

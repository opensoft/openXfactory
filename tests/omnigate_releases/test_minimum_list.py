"""Keep the minimum list for omniGate equal to the shared examples."""

import json
from copy import deepcopy
from hashlib import sha256
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "scripts/omnigate_rings/data"
LIST = json.loads(Path(__file__).with_name("minimum-list.json").read_bytes())
EVERY = "every release"
SERVICE = "every release that offers the service"


def examples():
    """The digests of every example, from the files themselves and not from their index."""
    found = {}
    for path in (DATA / "cases").glob("*/*.json"):
        variant, part, _ = path.name.split(".")
        case = found.setdefault(f"{path.parent.name}/{variant}", {})
        case[f"{part}_sha256"] = sha256(path.read_bytes()).hexdigest()
    return found


def problems(minimum):
    """Say what is wrong with a list, and name each case."""
    said, rows = [], []
    for group in minimum["groups"]:
        if group["applies_to"] not in (EVERY, SERVICE):
            said.append(f"{group['group']}: unknown releases")
        if group["group"] == "ring-rules":
            if group["applies_to"] != EVERY:
                said.append("ring-rules: must apply to every release")
            rows += group["cases"]
    listed = {row["id"]: {k: v for k, v in row.items() if k != "id"} for row in rows}
    if len(listed) != len(rows):
        said.append("ring-rules: a case is listed twice")
    wanted = examples()
    for case in sorted(wanted.keys() | listed.keys()):
        if case not in listed:
            said.append(f"{case}: missing")
        elif case not in wanted:
            said.append(f"{case}: no such example")
        elif listed[case] != wanted[case]:
            said.append(f"{case}: other digest")
    return said


def test_the_list_has_every_shared_example():
    assert problems(LIST) == []
    coverage = json.loads((DATA / "coverage.json").read_bytes())
    [rings] = [group for group in LIST["groups"] if group["group"] == "ring-rules"]
    assert rings["contract_version"] == coverage["schema_version"]
    assert {row["id"].split("/")[0] for row in rings["cases"]} == {family["id"] for family in coverage["families"]}
    assert (len(coverage["families"]), len(rings["cases"])) == (40, 90)


def test_a_weaker_list_is_noticed():
    def edited(change):
        minimum = deepcopy(LIST)
        change(minimum["groups"][0])
        return problems(minimum)

    first = LIST["groups"][0]["cases"][0]
    case = first["id"]
    assert edited(lambda group: group["cases"].pop(0)) == [f"{case}: missing"]
    for digest in ("input_sha256", "expected_sha256"):
        assert edited(lambda group: group["cases"][0].update({digest: "0" * 64})) == [f"{case}: other digest"]
        assert edited(lambda group: group["cases"][0].pop(digest)) == [f"{case}: other digest"]
    assert edited(lambda group: group["cases"][0].update(id="Z99/permit")) == [f"{case}: missing", "Z99/permit: no such example"]
    assert edited(lambda group: group["cases"].append(first)) == ["ring-rules: a case is listed twice"]
    assert edited(lambda group: group.update(applies_to=SERVICE)) == ["ring-rules: must apply to every release"]
    assert edited(lambda group: group.update(applies_to="some releases"))[0] == "ring-rules: unknown releases"

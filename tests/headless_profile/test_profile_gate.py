"""CI guard for provisional profile JUnit identities and bundle separation."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

import pytest

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "scripts/headless_profile/data"
PREFIX = "tests.headless_profile."
DEFERRED = {"K02", "K03", "K06", "K09", "K10"}
TESTS_DIGEST = "279f8d2efce98f3e0b0258260a758be5691d053a9d5cd9dda6ed2c61e4e7778f"


def guard(condition, reason):
    if not condition:
        raise ValueError(reason)


def required():
    cases = json.loads((DATA / "cases.json").read_text())["cases"]
    nodes = {case["node"] for case in cases if case["id"] not in DEFERRED}
    guard(len(nodes) == 73, "scenario coverage")
    for table in ("tracking", "worker"):
        vectors = json.loads((DATA / (table + "-vectors.json")).read_text())["cases"]
        for language in ("python", "node"):
            for item in vectors:
                nodes.add(
                    f'tests/headless_profile/test_{language}_decisions.py::test_vector[{table}-{item["id"]}]'
                )
    return nodes


def gate(root):
    collected = []
    for node in root.iter("testcase"):
        classname = node.get("classname", "")
        if not classname.startswith(PREFIX):
            continue
        name = classname.replace(".", "/") + ".py::" + node.get("name", "")
        guard(not any(node.find(k) is not None for k in ("skipped", "failure", "error")), name)
        collected.append(name)
    guard(set(Counter(collected).values()) == {1}, "duplicate or empty profile run")
    guard(required() <= set(collected), "missing required profile checks")
    actual = hashlib.sha256("\n".join(sorted(collected)).encode()).hexdigest()
    guard(actual == TESTS_DIGEST, "unexpected profile collection " + actual)
    return len(collected)


def test_workflow_and_manifest():
    workflow = (ROOT / ".github/workflows/pytest-suite.yml").read_text()
    assert "python3 tests/headless_profile/test_profile_gate.py pytest-report.xml" in workflow
    assert 'pytest tests/ -q -m "not postgres" --junitxml=pytest-report.xml' in workflow
    for token in (
        "scripts/headless_profile/",
        "check-headless-architecture.py",
        "validate-headless-",
        "templates/headless-profile/",
    ):
        assert token not in (ROOT / "contracts/manifest.yaml").read_text()
    assert len(required()) == 229


@pytest.mark.parametrize("tag", ["failure", "error", "skipped", "duplicate", "missing"])
def test_refuse_incomplete(tag):
    root = ET.Element("testsuite")
    for entry in sorted(required()):
        path, name = entry.split("::")
        node = ET.SubElement(root, "testcase", classname=path[:-3].replace("/", "."), name=name)
    if tag == "duplicate":
        root.append(node)
    elif tag == "missing":
        root.remove(node)
    else:
        ET.SubElement(node, tag)
    with pytest.raises(ValueError, match="duplicate|missing|headless_profile"):
        gate(root)


if __name__ == "__main__":
    print(gate(ET.parse(sys.argv[1]).getroot()), "unique headless profile tests passed")

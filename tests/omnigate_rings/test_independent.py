from scripts.omnigate_rings.compare import NODE, independent
from scripts.omnigate_rings.corpus import collect


def test_independent_consumer():
    src = NODE.read_text()
    assert (
        "node:child_process" not in src
        and ".expected.json" not in src
        and "readFileSync(" not in src
    )
    for data, expected in collect():
        assert independent(data) == dict(expected, kind="report"), (
            data["case"],
            data["variant"],
        )

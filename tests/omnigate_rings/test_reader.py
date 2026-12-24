from scripts.omnigate_rings.corpus import collect
from scripts.omnigate_rings.reader import run


def test_reference_answers():
    for data, expected in collect():
        assert run(data) == dict(expected, kind="report"), (
            data["case"],
            data["variant"],
        )

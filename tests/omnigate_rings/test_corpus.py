from copy import deepcopy

import pytest

from scripts.omnigate_rings.corpus import collect, inventory
from scripts.omnigate_rings.loader import DATA, Invalid, loads


def test_integrity():
    cases = list(collect())
    assert len({a["case"] for a, b in cases}) == 40
    assert all("expected" not in inp and "steps" not in inp for inp, _ in cases)
    rows = loads((DATA / "cases/index.json").read_bytes())["cases"]
    for edit in (
        rows[:-1],
        rows + [rows[0]],
        [dict(rows[0], input="../escape")] + rows[1:],
        [dict(rows[0], owner="wrong")] + rows[1:],
    ):
        with pytest.raises(Invalid):
            inventory(edit)
    stale = deepcopy(rows)
    stale[0]["input_sha256"] = "0" * 64
    with pytest.raises(Invalid):
        list(collect(rows=stale))

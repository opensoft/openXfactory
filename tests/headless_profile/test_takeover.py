import pytest

from scripts.headless_profile.cases import takeover
from scripts.headless_profile.driver import isolated


@pytest.mark.parametrize("case_id", ["H14", "H15", "H16", "H18", "H19", "H20", "H21"])
def test_scenario(case_id):
    with isolated("flat", seed=417) as lane:
        takeover.run(lane, case_id)
        assert lane.checks and len(lane.checks) == len(takeover.EXPECTED[case_id])
        assert tuple(lane.checks) == takeover.EXPECTED[case_id]

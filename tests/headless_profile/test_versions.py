import pytest

from scripts.headless_profile.cases import versions
from scripts.headless_profile.driver import isolated


@pytest.mark.parametrize("case_id", ["C03", "C04", "C05", "C06", "C07", "C08", "C09"])
def test_scenario(case_id):
    with isolated("flat", seed=417) as lane:
        versions.run(lane, case_id)
        assert lane.checks and len(lane.checks) == len(versions.EXPECTED[case_id])
        assert tuple(lane.checks) == versions.EXPECTED[case_id]

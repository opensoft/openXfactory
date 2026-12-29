from pathlib import Path

import pytest

from scripts.headless_profile.document import Finding
from scripts.headless_profile.driver import Session, controls, isolated, configuration

ROOT = Path(__file__).resolve().parents[2]
FIX = ROOT / "tests/headless_profile/fixtures/isolated"


@pytest.mark.parametrize("case_id", ["K04", "K05", "K07"])
def test_scenario(case_id):
    if case_id == "K04":
        with pytest.raises(Finding, match="replayed-evidence"):
            with isolated("flat", "replay", seed=41) as lane:
                lane.probe()
    elif case_id == "K05":
        with pytest.raises(Finding, match="undetected-defect"):
            controls(41, negative="miss-control")
        with pytest.raises(Finding, match="replayed-evidence"):
            controls(41, negative="replay")
        proof = controls(41)
        assert proof["positive"]["effects"] == 1 and proof["negative"]["effects"] == 2
    else:
        for fields in [
            dict(lane="managed"),
            dict(redirect="managed"),
            dict(verdict="pass"),
            dict(model="managed"),
            dict(url="http://example.invalid"),
        ]:
            with pytest.raises(Finding):
                configuration(
                    dict(
                        schema_version=1,
                        kind="isolated-target",
                        model="flat",
                        lane="disposable",
                        defect="none",
                    )
                    | fields
                )


def test_actual_duplicate_and_repeated_seed():
    with isolated("flat", "duplicate", seed=41) as lane:
        with pytest.raises(Finding, match="duplicate-execution"):
            lane.probe()
        assert lane.provider.count() == (2, 2)
    with isolated("flat", seed=41) as a, isolated("nested", seed=41) as b:
        assert a.challenge != b.challenge
        assert a.probe()["reference"] != b.probe()["reference"]
        assert a.provider.effects[0]["challenge"] == a.challenge
        assert b.provider.effects[0]["challenge"] == b.challenge

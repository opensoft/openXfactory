import shutil
from copy import deepcopy

from scripts.headless_profile import equivalence as eq
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "scripts/headless_profile/data"
EX = DATA / "examples"


def sample(name):
    return json.loads((EX / (name + ".json")).read_text())


@pytest.fixture(scope="module")
def run():
    cases = eq.schedule(5073)
    return cases, eq.exercise(cases)


@pytest.mark.parametrize("case_id", ["R04", "R05", "R06"])
def test_scenario(case_id, run):
    cases, observations = run
    if case_id == "R04":
        result = eq.compare(5073, cases, observations)
        assert result["pinned"] == 78 and result["generated"] == 80
        assert result["languages"] == ["node", "python"]
        for key, (_, expected) in cases.items():
            assert observations["python"][key] == observations["node"][key] == expected
            assert expected is None or expected["effects"] == 0
    elif case_id == "R05":
        original = sample("durable")["overlay"]
        eq.overlay(dict(original, max_attempts=1), 3)
        for key in original:
            with pytest.raises(ValueError):
                eq.overlay(original | {key: 4 if key == "max_attempts" else False}, 3)
    else:
        assert eq.schedule(5073) == cases and eq.schedule(5074) != cases
        fake = deepcopy(observations)
        fake["node"]["seed-0-inflight"]["decision"] = "send"
        with pytest.raises(ValueError, match="5073.*node.*seed-0-inflight"):
            eq.compare(5073, cases, fake)
        for lang in ("python", "node"):
            fake = deepcopy(observations)
            fake[lang]["worker-stalled"]["decision"] = "send"
            with pytest.raises(ValueError, match="worker-stalled"):
                eq.compare(5073, cases, fake)


def test_no_missing_or_extra(run):
    cases, obs = run
    for name in ("node", "python"):
        with pytest.raises(ValueError):
            eq.compare(5073, cases, {name: obs[name]})
        with pytest.raises(ValueError):
            eq.compare(5073, cases, obs | {name: obs[name] | {"extra": None}})
        sub = dict(cases)
        del sub["worker-stalled"]
        with pytest.raises(ValueError):
            eq.compare(5073, sub, {k: {i: v[i] for i in sub} for k, v in obs.items()})
    with pytest.raises(ValueError):
        eq.exercise(cases, commands={"python": ["python3"], "node": ["missing-interpreter-050"]})


@pytest.mark.parametrize("name", ["tracking", "worker", "worker-vectors"])
def test_changed_input(name, tmp_path):
    for src in DATA.glob("*.json"):
        shutil.copy(src, tmp_path)
    path = tmp_path / (name + ".json")
    raw = json.loads(path.read_bytes())
    if "cases" in raw:
        raw["cases"][1] = raw["cases"][0]
    else:
        raw["nodes"]["access"][4] = "stop:wrong"
    path.write_text(json.dumps(raw))
    with pytest.raises(ValueError, match="digest"):
        eq.schedule(1, tmp_path)

from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from scripts.omnigate_rings.decisions import Engine

from .fixtures import offer, race, replay_cases, world


def test_serial_and_real_race():
    replay_cases("C05")
    e = Engine(race())
    start = Barrier(2)

    def run(r):
        start.wait(timeout=5)
        return e.apply(offer("reserve", r, job=r, seq=r))

    with ThreadPoolExecutor(max_workers=2) as pool:
        result = list(pool.map(run, "yz"))
    assert sorted(r["decision"]["reason"] for r in result) == [
        "capacity_exhausted",
        "reserved",
    ]
    assert len(e.state["reservations"]) == 3
    w = world()
    w["devices"]["pc1"]["selected"]["x"]["share"] = 0
    assert (
        Engine(w).apply(offer("reserve", "x"))["decision"]["reason"]
        == "capacity_exhausted"
    )

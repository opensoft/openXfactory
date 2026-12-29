import time
from concurrent.futures import ThreadPoolExecutor
from .access import inventory
from ..document import require


def due(s, occurrence, missed=False):
    return s.app.call(
        control="due",
        occurrence=occurrence,
        token=s.enroll("job"),
        challenge=s.challenge,
        missed=missed,
        policy="skip",
    )


def h01(s):
    s.expect(not (s.app.directory / "ui").exists(), "ui")
    s.expect(due(s, 5)["status"] == "verified", "due")
    s.call("/v1/list")
    s.expect(s.provider.count() == (1, 1), "one")


def h02(s):
    before = due(s, 6)
    s.reboot()
    s.expect(due(s, 6)["handle"] == before["handle"] and s.provider.count() == (1, 1), "once")
    s.expect(
        due(s, 2, missed=True)["status"] == "skipped" and s.provider.count() == (1, 1), "missed"
    )


def h03(s):
    s.setting(owner=False)
    s.expect(due(s, 8)["status"] == "blocked", "owner")
    s.expect(not s.call("/v1/eligibility", readiness=True)["ready"], "not-ready")
    s.setting(owner=True, writer=False)
    s.expect(due(s, 9)["status"] == "blocked", "writer")


def h04(s):
    held = s.admit("held")
    arrived, release = s.provider.stall(held["ref"])
    deadline = inventory()["jobs"][0]["deadline_seconds"]
    with s.app.peer() as worker, ThreadPoolExecutor(max_workers=1) as pool:
        token = worker.call(enroll="worker")["token"]
        task = pool.submit(worker.call, control="tick", key="held", token=token)
        try:
            require(arrived.wait(10), "missing-stall")
            start = time.monotonic()
            other = s.admit("other", token=s.enroll(scope="other"))
            s.expect(s.tick("other", s.enroll(scope="other"))["status"] == "verified", "unrelated")
            s.expect(due(s, 10)["status"] == "verified", "schedule")
            s.expect(not task.done() and time.monotonic() - start < deadline, "progress")
            s.expect(s.provider.count(other["ref"]) == (1, 1), "no-shared-failure")
            s.setting(source=False)
            require(not s.call("/v1/eligibility", readiness=True)["ready"], "shared-dependency")
        finally:
            release.set()
        require(task.result(timeout=5)["status"] == "verified", "stalled-work")


def h05(s):
    s.admit("done")
    s.setting(failed=["done", "blocked"])
    s.tick("done", s.enroll("worker"))
    s.expect(s.app.call(control="scan")["failed"] == ["blocked"], "peer")


EXPECTED = {
    "H01": (
        "ui",
        "due",
        "one",
    ),
    "H02": (
        "once",
        "missed",
    ),
    "H03": (
        "owner",
        "not-ready",
        "writer",
    ),
    "H04": (
        "unrelated",
        "schedule",
        "progress",
        "no-shared-failure",
    ),
    "H05": ("peer",),
}

SCENARIOS = {"H01": h01, "H02": h02, "H03": h03, "H04": h04, "H05": h05}


def run(s, case_id):
    SCENARIOS[case_id](s)

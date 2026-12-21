from ..document import require
from .schedule import due


def h11(s):
    s.app.call(control="snapshot")
    work = s.admit("silent")
    s.setting(late_sink=True)
    s.expect(
        s.tick("silent")["status"] == "uncertain" and s.provider.count() == (1, 1), "lost-sink"
    )
    s.app.call(control="rewind")
    s.expect(s.admit("other")["status"] == "suspended", "frozen")
    recovered = s.app.call(control="restore", ceiling=True, inventory=True)
    s.expect(recovered["generation"] > work["generation"], "generation")
    s.setting(late_sink=False)
    after = s.call("/v1/evidence", s.enroll("reader"), key="silent")
    s.expect(after["cleanup"] and not after["markers"] and after["ref"] == work["ref"], "markers")
    s.expect(
        s.admit("silent")["handle"] == work["handle"] and s.provider.count() == (1, 1), "replay"
    )
    s.setting(now=60)
    s.expect(s.admit("silent")["status"] == "expired", "expiry")


def h13(s):
    s.app.call(control="snapshot")
    work = s.admit("silent")
    s.tick("silent")
    s.app.call(control="rewind")
    s.reboot()
    refused = s.admit("silent", token=s.enroll(grant=False))
    require(refused["status"] == "revoked", "denied-during-restore")
    for field in ("inventory", "ceiling"):
        args = {"inventory": True, "ceiling": True, field: False}
        require(s.app.call(control="restore", **args)["status"] == "suspended", "incomplete")
        require(s.admit("blocked")["status"] == "suspended", "frozen")
        require(due(s, 12)["status"] == "blocked", "blocked-schedule")
    s.app.call(control="restore", inventory=True, ceiling=True)
    s.expect(s.call("/v1/operations", s.enroll("reader"))["items"] == [work["handle"]], "silent")
    s.expect(
        s.tick("silent", generation=1)["status"] == "stale" and s.provider.count() == (1, 1),
        "fenced",
    )


EXPECTED = {
    "H11": (
        "lost-sink",
        "frozen",
        "generation",
        "markers",
        "replay",
        "expiry",
    ),
    "H13": (
        "silent",
        "fenced",
    ),
}

SCENARIOS = {"H11": h11, "H13": h13}


def run(s, case_id):
    SCENARIOS[case_id](s)

from concurrent.futures import ThreadPoolExecutor

from ..document import require


def failed(s, key="k", **options):
    work = s.admit(key)
    s.provider.configure(work["ref"], **options)
    return s.tick(key)


def claim(s, key="k"):
    return s.app.call(control="claim", key=key, token=s.token)["generation"]


def recover(s, generation, op="recover", key="k"):
    return s.app.call(control=op, key=key, generation=generation, token=s.token)


def h14(s):
    w = s.admit("k")
    arrived, release = s.provider.stall(w["ref"])
    with s.app.peer() as worker, ThreadPoolExecutor(max_workers=1) as pool:
        token = worker.call(enroll="worker")["token"]
        task = pool.submit(worker.call, control="tick", key="k", token=token)
        try:
            require(arrived.wait(10), "missing-stall")
            s.reboot()
            gen = claim(s)
            require(gen > w["generation"], "replacement")
            require(s.tick("k", generation=w["generation"])["status"] == "stale", "old-tick")
            require(recover(s, gen)["status"] == "verified", "successor")
        finally:
            release.set()
        s.expect(task.result(timeout=5)["status"] == "stale", "late")
    s.reboot()
    proof = s.call("/v1/evidence", key="k")
    s.expect(
        proof["status"] == "verified"
        and proof["generation"] == gen
        and proof["handle"] == w["handle"]
        and s.provider.count(w["ref"]) == (1, 1),
        "reconcile",
    )


def h15(s):
    w = failed(s, lose=True, blind=True)
    gen = claim(s)
    s.expect(recover(s, gen)["status"] == "suspended" and s.provider.count() == (1, 1), "uncertain")
    s.expect(s.call("/v1/evidence", key="k")["status"] == "unverified", "no-proof")


def h16(s):
    w = failed(s, hold=True, fence=False)
    gen = claim(s)
    s.expect(recover(s, gen, "fence")["status"] == "unsupported", "lease")
    s.expect(recover(s, gen)["status"] == "suspended" and s.provider.count() == (1, 0), "no-resend")
    s.provider.release(w["ref"])
    s.expect(recover(s, gen)["status"] == "verified" and s.provider.count() == (1, 1), "accepted")


def h18(s):
    w = failed(s, lose=True, blind=True, dedup=True)
    s.reboot()
    gen = claim(s)
    s.setting(dedup_all=True, horizon=10, valid_through=9)
    s.expect(recover(s, gen)["status"] == "suspended", "expired")
    s.setting(valid_through=10, credential=False)
    s.expect(recover(s, gen)["status"] == "blocked", "lost-grant")
    s.setting(credential=True)
    after = recover(s, gen)
    s.expect(after["worker"] != w["worker"] and after["acquisition"] != w["acquisition"], "job")
    s.expect(
        all(
            "credential" not in row and "token" not in row
            for row in [w, after, *s.provider.attempts]
        ),
        "clean",
    )
    s.expect(s.provider.count() == (2, 1), "covered")


def h19(s):
    w = failed(s, lose=True, dedup=True)
    gen = claim(s)
    s.setting(dedup_all=True, horizon=10, valid_through=50)
    s.expect(
        recover(s, gen)["status"] == "verified" and s.provider.count() == (1, 1), "accept-first"
    )
    s.expect(s.provider.effects[0]["ref"] == w["ref"], "same")


def h20(s):
    for side in (["before", "after"] if s.seed % 2 else ["after", "before"]):
        w = failed(s, side, hold=True)
        ref = w["ref"]
        generation = claim(s, side)
        if side == "before":
            require(s.provider.release(ref)["status"] == "accepted", "early")
        require(recover(s, generation, "fence", side)["status"] == "confirmed", "fence")
        if side == "after":
            require(s.provider.release(ref)["status"] == "rejected", "late")
            s.provider.configure(ref, stale=True)
            require(recover(s, generation, key=side)["status"] == "suspended", "stale-miss")
            s.provider.configure(ref, stale=False)
        require(recover(s, generation, key=side)["status"] == "verified", "verification")
        require(s.provider.count(ref) == ((1, 1) if side == "before" else (2, 1)), "effect-order")
        events = [op for name, op in s.provider.trace if name == ref]
        require(events.index("fence") < events.index("lookup"), "readback")
    s.expect(s.provider.count() == (3, 2), "two-orders")
    w = failed(s, "repeat", hold=True)
    ref = w["ref"]
    gen = claim(s, "repeat")
    require(recover(s, gen, "fence", "repeat")["status"] == "confirmed", "first-fence")
    require(s.provider.release(ref)["status"] == "rejected", "first-late-send")
    s.provider.configure(ref, hold=True)
    require(recover(s, gen, key="repeat")["status"] == "uncertain", "second-interruption")
    require(recover(s, gen, key="repeat")["status"] == "suspended", "spent-fence")
    require(recover(s, gen, "fence", "repeat")["status"] == "stale", "same-generation")
    newer = claim(s, "repeat")
    require(recover(s, newer, "fence", "repeat")["status"] == "confirmed", "new-fence")
    require(s.provider.release(ref)["status"] == "rejected", "second-late-send")
    s.expect(
        recover(s, newer, key="repeat")["status"] == "verified" and s.provider.count(ref) == (3, 1),
        "second-fence",
    )


def h21(s):
    s.admit("revoked")
    s.setting(revoke_prepared=True)
    s.expect(s.tick("revoked")["status"] == "blocked" and s.provider.count() == (0, 0), "recheck")


EXPECTED = {
    "H14": (
        "late",
        "reconcile",
    ),
    "H15": (
        "uncertain",
        "no-proof",
    ),
    "H16": (
        "lease",
        "no-resend",
        "accepted",
    ),
    "H18": (
        "expired",
        "lost-grant",
        "job",
        "clean",
        "covered",
    ),
    "H19": (
        "accept-first",
        "same",
    ),
    "H20": ("two-orders", "second-fence"),
    "H21": ("recheck",),
}

SCENARIOS = {"H14": h14, "H15": h15, "H16": h16, "H18": h18, "H19": h19, "H20": h20, "H21": h21}


def run(s, case_id):
    SCENARIOS[case_id](s)

"""Private synthetic service. The job supplies clocks and failure barriers out of band."""

import hashlib
import json
import os
from pathlib import Path
import secrets
import socket
import sqlite3
import sys

model, defect, channel = sys.argv[1:]
catalog = json.loads(Path(__file__).with_name("catalog.json").read_bytes())["artifacts"]
artifacts = {(item["part"], item["version"]): item for item in catalog}
grants = {}
audits = {}
wire = socket.socket(fileno=int(channel)) if int(channel) >= 0 else None
db = sqlite3.connect("journal")
db.execute("ATTACH DATABASE 'history' AS history")
for store in ("main", "history"):
    db.execute(f"CREATE TABLE IF NOT EXISTS {store}.ops (key TEXT PRIMARY KEY, body TEXT)")
db.commit()
roles = (
    "discover list eligibility operations status evidence decisions command approve revoke".split()
)
paths = {"/v1/" + name: name for name in roles}
paths.update({"/" + k + "/command": "command" for k in ("rpc", "adapter", "schedule")})
state = dict(
    sink=True,
    source=True,
    now=0,
    adapter=True,
    scheduler=True,
    writer=True,
    owner=True,
    restore=False,
    failed=[],
    version="1",
    late_sink=False,
)
initial = dict(
    actor=True,
    grant=True,
    revision=3,
    approval=["original", 3],
    intent="original",
    job=True,
    purpose=True,
    scope="one",
    kind="machine",
    consent=True,
    origin="client",
)


state["restore"] = bool(db.execute("SELECT name FROM sqlite_master WHERE name='frozen'").fetchone())


def read(key):
    row = db.execute("SELECT body FROM ops WHERE key=?", (key,)).fetchone()
    return json.loads(row[0]) if row else None


db.execute("CREATE TABLE IF NOT EXISTS ingress (at INTEGER)")
db.execute("CREATE TABLE IF NOT EXISTS history.attempts (key TEXT, generation INTEGER, body TEXT)")
db.commit()


RESTORING = object()


def save(record, expected):
    """Compare and write under one lock, including the independent attempt history."""
    with db:
        db.execute("BEGIN IMMEDIATE")
        if expected is not RESTORING:
            if db.execute("SELECT name FROM sqlite_master WHERE name='frozen'").fetchone():
                return False
            if read(record["key"]) != expected:
                return False
        if "generation" in record:
            db.execute(
                "INSERT INTO history.attempts VALUES (?,?,?)",
                (record["key"], record["generation"], json.dumps(record)),
            )
        for store in ("main", "history"):
            db.execute(
                f"INSERT OR REPLACE INTO {store}.ops VALUES (?, ?)",
                (record["key"], json.dumps(record)),
            )

    return True


def provider(op, work):
    """A short-lived worker issues its request on the inherited job channel."""
    message = dict(
        op=op,
        ref=work["ref"],
        generation=work["generation"],
        challenge=work["challenge"],
        handle=work["handle"],
    )
    incoming, outgoing = os.pipe()
    pid = os.fork()
    if pid == 0:
        try:
            os.close(incoming)
            wire.sendall(json.dumps(message).encode() + b"\n")
            with wire.makefile("rb") as replies:
                answer = replies.readline()
            os.write(outgoing, answer)
        finally:
            os._exit(0)
    os.close(outgoing)
    try:
        data = os.read(incoming, 4096)
    finally:
        os.close(incoming)
        os.waitpid(pid, 0)
    return json.loads(data) | dict(worker=pid)


def settle(work, expected):
    work.update(status="verified", cleanup=True, markers=False, settled=state["now"])
    return work if save(work, expected) else dict(status="stale")


def restore(q):
    if q["control"] == "snapshot":
        with db:
            db.execute("CREATE TABLE snapshot AS SELECT * FROM ops")
        return dict(status="saved")
    if q["control"] == "rewind":
        with db:
            db.execute("DELETE FROM ops")
            db.execute("INSERT INTO ops SELECT * FROM snapshot")
            db.execute("CREATE TABLE IF NOT EXISTS frozen (flag INTEGER)")
        state["restore"] = True
        return dict(status="suspended")
    history = [json.loads(r[0]) for r in db.execute("SELECT body FROM history.ops")]
    if not state["restore"] or not q["inventory"] or not q["ceiling"]:
        return dict(status="suspended")
    high = db.execute("SELECT coalesce(max(generation),0) FROM history.attempts").fetchone()[0]
    for work in history:
        if "ref" not in work:
            save(work, RESTORING)
            continue
        work["generation"] = high + 1
        if work["attempt"]:
            if provider("fence", work)["status"] != "confirmed":
                return dict(status="suspended")
            observed = provider("lookup", work)
            if observed["status"] != "accepted" or not observed.get("authoritative"):
                return dict(status="suspended")
            if work["status"] != "verified":
                settle(work, RESTORING)
                continue
        save(work, RESTORING)
    with db:
        db.execute("DROP TABLE frozen")
    state["restore"] = False
    return dict(status="recovered", generation=high + 1)


def takeover(q):
    work = read(q["key"])
    if state["restore"]:
        return dict(status="suspended")
    previous = work.copy()
    if q["control"] == "claim":
        work["generation"] += 1
        if not save(work, previous):
            return dict(status="stale")
        return dict(generation=work["generation"])
    if work["generation"] != q["generation"]:
        return dict(status="stale")
    if work["status"] != "uncertain":
        return work
    if q["control"] == "fence":
        if work["generation"] <= work["last_attempt"]:
            return dict(status="stale")
        return provider("fence", work)
    if not state["sink"] or state["late_sink"]:
        return dict(status="suspended")
    result = provider("lookup", work)
    if result["status"] == "accepted" and result.get("authoritative"):
        return settle(work, previous)
    guarantee = state.get("dedup_all") and state.get("horizon", 0) <= state.get("valid_through", -1)
    if (
        work["generation"] > work["last_attempt"]
        and state.get("fence_received") == work["generation"]
        and state.get("fence_ref") == work["ref"]
    ):
        guarantee = guarantee or (result["status"] == "absent" and result.get("authoritative"))
    if not guarantee:
        return dict(status="suspended")
    return advance(work, grants[q["token"]], q, recovering=True)


def control(q):
    op = q["control"]
    if op in ("snapshot", "rewind", "restore"):
        return restore(q)
    if op in ("claim", "fence", "recover"):
        if authorize(grants[q["token"]]) != "permit":
            return dict(status="blocked")
        result = takeover(q)
        if op == "fence" and result["status"] == "confirmed":
            state.update(fence_received=result["generation"], fence_ref=read(q["key"])["ref"])
        return result
    if op == "gap":
        with db:
            db.execute("INSERT INTO ingress VALUES (?)", (state["now"],))
        return dict(status="gap")
    if op == "retire":
        last = db.execute("SELECT coalesce(max(at),0) FROM ingress").fetchone()[0]
        if state["now"] - last < max(60, q["cadence"]):
            return dict(status="blocked")
        state["adapter"] = False
        return dict(status="disabled")
    if op == "switch":
        part = q["component"]
        selected = artifacts.get((part, q["version"]))
        if selected is None:
            return dict(status="unknown")
        if part in ("worker", "queue", "store"):
            for row in db.execute("SELECT body FROM ops"):
                pending = json.loads(row[0])
                if pending["status"] == "pending" and pending["version"] not in selected["reads"]:
                    return dict(status="unreadable")
        if part == "worker":
            state["version"] = selected["version"]
        identity = hashlib.sha256(json.dumps(selected, sort_keys=True).encode()).hexdigest()
        state.setdefault("components", {})[part] = identity
        return dict(components=state["components"])
    if op == "audit":
        return audits.get(q["correlation"], {})
    if op == "scan":
        state["failed"] = [
            key for key in state["failed"] if not read(key) or read(key)["status"] != "verified"
        ]
        return dict(failed=state["failed"])
    if op == "due":
        if not all(state[k] for k in ("owner", "writer", "scheduler", "sink")) or state["restore"]:
            return dict(status="blocked")
        if q.get("missed") and q["policy"] == "skip":
            return dict(status="skipped")
        actor = grants.get(q["token"])
        if not actor or actor["kind"] != "job" or authorize(actor) != "permit":
            return dict(status="deny")
        key = "due-" + str(q["occurrence"])
        row = admit(q | dict(key=key, correlation=key), actor)
        return advance(row, actor, q)
    if op == "tick":
        actor = grants.get(q["token"])
        if not actor or authorize(actor) != "permit":
            return dict(status="blocked")
        work = read(q["key"])
        if work["scope"] != actor["scope"]:
            return dict(status="blocked")
        if q.get("generation", work["generation"]) != work["generation"]:
            return dict(status="stale")
        if state.get("revoke_prepared"):
            actor["grant"] = False
        return advance(work, actor, q)
    if op == "settings":
        state.update(q["values"])
    elif op == "revoke":
        grants[q["subject"]]["grant"] = False
    else:
        return dict(status="unsupported")
    return dict(status="ok")


def authorize(actor):
    if not state["source"] or not state["sink"]:
        return "unavailable"
    if not actor.get("grant"):
        return "revoked"
    if not all(actor.get(k) for k in ("actor", "consent", "purpose", "job")):
        return "deny"
    if actor["origin"] == "advisory" or actor.get("admitted") is False:
        return "deny"
    if actor["revision"] != 3:
        return "stale"
    if actor["approval"] != [actor["intent"], 3]:
        return "missing-approval"
    return "permit"


def admit(q, actor):
    key = q["key"]
    old = read(key)
    intent = [q.get(k) for k in ("purpose", "selection", "revision", "subject")]
    if old:
        if old["scope"] != actor["scope"]:
            return dict(status="deny")
        if old["status"] == "refused":
            return dict(status="terminal")
        if old.get("settled") is not None and state["now"] - old["settled"] >= 60:
            return dict(status="expired")
        if old["intent"] != intent:
            return dict(status="conflict")
        return old
    if state["restore"]:
        return dict(status="suspended")
    if state.pop("cut", None) == "before":
        os._exit(0)
    work = dict(
        key=key,
        handle=secrets.token_hex(12),
        ref=secrets.token_hex(12),
        correlation=q["correlation"],
        challenge=q["challenge"],
        intent=intent,
        scope=actor["scope"],
        status="pending",
        generation=1,
        attempt=0,
        markers=True,
        cleanup=False,
        version=state["version"],
    )
    payload = [work["handle"], work["ref"]]
    work["payload"] = {"identity": payload} if work["version"] == "2" else payload
    if not save(work, None):
        return admit(q, actor) if read(key) else dict(status="suspended")
    if state.pop("disconnect", False):
        os._exit(0)
    return work


def advance(work, actor, q, *, recovering=False):
    if work["status"] != ("uncertain" if recovering else "pending"):
        return work
    if (
        authorize(actor) != "permit"
        or not state["writer"]
        or not state["sink"]
        or state["restore"]
        or not state.get("credential", True)
    ):
        return dict(status="blocked")
    reader = artifacts[("worker", state["version"])]
    payload = work["payload"]
    if work["version"] not in reader["reads"] or (
        payload["identity"] if work["version"] == "2" else payload
    ) != [work["handle"], work["ref"]]:
        return dict(status="unreadable")
    previous = work.copy()
    work["last_attempt"] = work["generation"]
    state.pop("fence_received", None)
    work["attempt"] += 1
    work["acquisition"] = secrets.token_hex(8)
    work["status"] = "uncertain"
    if not save(work, previous):
        return dict(status="stale")
    issued = work.copy()
    reply = provider("send", work)
    if defect == "duplicate" or (defect == "case-duplicate" and work["key"] == "protected"):
        provider("send", work)
    work["worker"] = reply["worker"]
    if reply["status"] == "accepted" and not state["late_sink"]:
        work.update(status="verified", cleanup=True, markers=False, settled=state["now"])
    return work if save(work, issued) else dict(status="stale")


def request(q):
    if "control" in q:
        return control(q)
    if "enroll" in q:
        name = q["enroll"]
        if name not in ("client", "reader", "job", "human", "worker", "delegated"):
            return dict(status="deny")
        token = secrets.token_hex(16)
        grants[token] = initial | {"kind": name} | q.get("facts", {})
        return dict(token=token)
    if q.get("path") == "/adapter/command":
        with db:
            db.execute("INSERT INTO ingress VALUES (?)", (state["now"],))
    actor = grants.get(q.get("token"))
    if not actor:
        return dict(status="deny")
    path = q["path"]
    if path in ("/private/callback", "/private/return"):
        return dict(status="callback" if actor["grant"] and actor.get("callback") else "deny")
    if path.startswith("/client/"):
        return dict(status="static" if (Path("ui") / "index.html").is_file() else "missing")
    role = paths.get(path)
    if not role or (path == "/adapter/command" and not state["adapter"]):
        return dict(status="unknown")
    if role == "eligibility" and q.get("readiness") and actor["grant"] and actor["actor"]:
        return dict(
            status="ok",
            ready=all(state[k] for k in ("owner", "writer", "sink", "source"))
            and not state["restore"],
        )
    status = authorize(actor)
    if (q.get("client") and q["client"] != actor["kind"]) or (
        q.get("browser") and not (actor.get("csrf") and actor.get("origin_ok"))
    ):
        status = "deny"
    audit = (
        dict(
            correlation=q.get("correlation"),
            policy=2,
            outcome=status,
            resource="item",
            actor=actor["kind"],
        )
        if state["sink"]
        else None
    )
    if audit and q.get("correlation"):
        audits[q["correlation"]] = audit
    if role == "evidence" and status == "revoked":
        return dict(status="missing")
    if status != "permit":
        if not state["restore"] and role == "command" and "key" in q and not read(q["key"]):
            save(dict(key=q["key"], scope=actor["scope"], status="refused"), None)
        return dict(status=status, audit=audit)
    if role == "approve" and "decision" in q:
        proof = actor.get("proof")
        valid = (
            actor["kind"] == "human"
            and proof == [q["decision"], q["fingerprint"]]
            and actor.get("fresh")
        )
        if valid:
            actor["fresh"] = False
            if q.get("key"):
                work = read(q["key"])
                if work["handle"] != q["decision"] or work["status"] != "uncertain":
                    return dict(status="deny")
                previous = work.copy()
                work.update(status="disposition", decision=q["decision"])
                if not save(work, previous):
                    return dict(status="stale")
        result = dict(status="recorded" if valid else "parked")
    elif role == "command":
        result = admit(q, actor)
    elif role == "list":
        item = dict(id="item")
        allowed = actor["scope"] == "one" and q.get("subject", "item") == "item"
        entries = [item if model == "flat" else dict(resource=item)] if allowed else []
        result = dict(status="ok", items=entries, total=len(entries))
    elif role == "discover":
        advertised = sorted(paths)
        if defect == "skip":
            advertised.remove("/rpc/command")
        result = dict(status="ok", paths=advertised, revision=3, versions=["1.0.0"])
    elif role == "operations":
        rows = [json.loads(r[0]) for r in db.execute("SELECT body FROM ops")]
        result = dict(
            status="ok",
            items=[w["handle"] for w in rows if w["scope"] == actor["scope"] and "handle" in w],
        )
    elif role in ("status", "evidence"):
        if "handle" in q:
            rows = (json.loads(r[0]) for r in db.execute("SELECT body FROM ops"))
            work = next(
                (
                    r
                    for r in rows
                    if r.get("handle") == q["handle"] and r["scope"] == actor["scope"]
                ),
                None,
            )
        else:
            work = read(q.get("key"))
        if not work or work["scope"] != actor["scope"]:
            result = dict(status="missing")
        elif role == "evidence" and work["status"] != "verified":
            result = dict(status="unverified")
        else:
            result = work
        if defect == "replay" and role == "evidence":
            result = result | dict(challenge="previous")
    else:
        result = dict(status="ok")
    if role == "evidence" and result["status"] == "missing":
        return result
    return result | dict(audit=audit)


for line in sys.stdin:
    print(json.dumps(request(json.loads(line))), flush=True)

"""Resolve declared requests without invoking a domain transport."""

from .document import Finding, require

READ = {"discover", "list", "eligibility", "operations", "status", "evidence", "decisions"}
WRITE = {"approve", "revoke", "command"}
RESULTS = {
    "ok",
    "deny",
    "conflict",
    "busy",
    "expired",
    "unavailable",
    "missing",
    "stale",
    "pending",
}


def discover(profile, observations, permitted):
    eligible = {b["id"] for b in profile["bindings"]} & permitted
    return dict(
        versions=profile["versions"],
        available=observations is not None,
        actions={k: v for k, v in (observations or {}).items() if k in eligible and v is not None},
    )


def translate(profile, code):
    matches = [o["result"] for o in profile["outcomes"] if o["code"] == code]
    require(len(matches) == 1, "unknown-outcome")
    return matches[0]


def check_bindings(profile, inventory):
    codes = {o["code"] for o in profile["outcomes"]}
    require(
        len(codes) == len(profile["outcomes"])
        and {o["result"] for o in profile["outcomes"]} == RESULTS,
        "outcomes",
    )
    roles = READ | (WRITE if profile["mode"] == "durable" else set())
    paths, actions, http = {}, set(), []
    for version in profile["versions"]:
        actual = {b["role"] for b in profile["bindings"] if b["version"] == version}
        require(actual == roles, "role-coverage")
    for b in profile["bindings"]:
        key = b["version"], b["id"]
        require(key not in actions and key[0] in profile["versions"], "operation-version")
        actions.add(key)
        role = b["role"]
        read = role in READ
        shape = "reference" if read else ("intent" if role == "command" else "proof")
        require(b["independent"] and b["input"] == shape and set(b["codes"]) == codes, "mapping")
        require(read or b["precondition"] == "revision", "revision")
        retry = b["retry"]
        require(0 < retry["delay"] <= retry["budget"] and retry["attempts"] > 0, "retry")
        require(any(p["transport"] in {"http", "rpc"} for p in b["paths"]), "no-client")
        for p in b["paths"]:
            address = key[0], p["transport"], p["path"]
            require(address not in paths, "ambiguous-path")
            paths[address] = (
                key[1],
                "read" if read else ("durable" if role == "command" else "decision"),
            )
            if p["transport"] == "http":
                http.append(
                    dict(
                        version=key[0],
                        operation=key[1],
                        method="GET" if read else "POST",
                        path=p["path"],
                        input=shape,
                        example=b["example"],
                    )
                )
    require(
        len(http) == len(profile["openapi"]) and all(x in http for x in profile["openapi"]),
        "openapi",
    )
    jobs = {j["id"]: j for j in inventory["jobs"]}
    require(len(jobs) == len(inventory["jobs"]), "job-identity")
    seen, scheduled = set(), set()
    for caller in inventory["callers"]:
        for r in caller["requests"]:
            address = r["version"], r["transport"], r["path"]
            if paths.get(address) != (r["operation"], r["effect"]):
                raise Finding("unmapped-path " + r["path"])
            seen.add(address)
            if r["transport"] == "schedule":
                job = jobs.get(r["job"])
                require(
                    job
                    and caller["principal"] == "machine"
                    and job["grant"] == caller["identity"]
                    and job["owner"] == caller["owner"],
                    "job-scope",
                )
                scheduled.add(r["job"])
            else:
                require(r["job"] == "none", "unexpected-job")
    require(seen == paths.keys() and scheduled == jobs.keys(), "inventory-coverage")

// Independent conformance reader. stdin is exactly one prevalidated input.
// No fixture paths, expectations, network, wall clock or reference implementation.
import { isDeepStrictEqual as same } from "node:util";
const version = "candidate.1";
function stop(reason, outcome = "deny") {
  throw new Refused(reason, outcome);
}
class Refused extends Error {
  constructor(reason, outcome) {
    super(reason);
    this.reason = reason;
    this.outcome = outcome;
  }
}
const wait = (reason) => stop(reason, "wait");
const requireFact = (fact, reason) => {
  if (!fact) stop(reason);
};
const record = (kind, values) => ({ kind, schema_version: version, ...values });
const zero = () => [0, 0, 0, 0];
const sum = (a, b) => a.map((v, i) => v + b[i]);
const min = (...args) =>
  args.reduce((left, right) => (left < right ? left : right));
const exceeds = (values, limits) => values.some((n, i) => n > limits[i]);
function ledger(state, d) {
  let device = zero();
  const rings = Object.create(null);
  for (const hold of Object.values(state.reservations))
    if (hold.device === d) {
      device = sum(device, hold.charge);
      rings[hold.ring] = sum(rings[hold.ring] ?? zero(), hold.charge);
    }
  return { device, rings };
}
const roles = {
  installer: ["prepare", "resume_setup"],
  broker: ["renew", "qualify"],
  host: ["deliver", "terminate", "reclaim", "reconcile"],
  domain: ["accept_result"],
  scheduler: ["reserve"],
  factory: ["provision"],
};
function authorize(x) {
  const { op, actor, device, ring, state, scope, f } = x;
  if (op === "discover") return;
  if (
    !device &&
    ["verify", "link", "join", "accept", "leave"].includes(op) &&
    actor === state.participant.person
  ) {
    requireFact(
      ["verify", "link"].includes(op) || state.participant.verified,
      "unverified",
    );
    return;
  }
  if (op === "verify" && actor === state.participant.person) return;
  if (
    op === "approve_install" &&
    actor === state.participant.person &&
    device &&
    actor !== device.owner
  )
    wait("owner_pending");
  requireFact(device && device.id === scope.device, "forbidden");
  let allowed;
  if (["verify", "link", "join", "accept", "leave"].includes(op))
    allowed = state.participant.person;
  else if (
    [
      "choose_route",
      "approve_install",
      "approve_plan",
      "preview",
      "pause",
      "stop",
      "resume",
      "disable",
      "withdraw",
    ].includes(op)
  )
    allowed = device.owner;
  else if (op === "usage" && actor === device.owner) return;
  else if (op === "dispatch") allowed = ring?.source;
  else if (["invite", "admit", "suspend", "usage"].includes(op))
    allowed = ring?.steward;
  else allowed = Object.keys(roles).find((key) => roles[key].includes(op));
  requireFact(allowed === actor, "forbidden");
  if (!["verify", "link"].includes(op))
    requireFact(
      state.participant.verified && device.person === state.participant.person,
      "unverified",
    );
  if (
    f.revoked &&
    ![
      "withdraw",
      "terminate",
      "reclaim",
      "reconcile",
      "leave",
      "suspend",
      "stop",
    ].includes(op)
  )
    stop("authority_revoked");
}
function identity(x) {
  const { state, op, p, f } = x;
  if (op === "discover") {
    const directory = Object.keys(state.rings)
      .sort()
      .map((k) => state.rings[k])
      .filter((r) => r.mode !== "private" && r.instance === null);
    return ["listed", { directory }];
  }
  const link = op === "link",
    person = state.participant;
  requireFact(link ? person.verified && f.both : f.proof, "unverified");
  requireFact(
    p.subject?.includes(":") &&
      (link || !person.subjects.length || person.subjects.includes(p.subject)),
    "unverified",
  );
  if (!person.subjects.includes(p.subject)) person.subjects.push(p.subject);
  person.verified = true;
  return [link ? "linked" : "verified"];
}
function install(x) {
  const { device: d, op, f, p, at, scope } = x;
  const route = op === "choose_route" ? p.route : d.route;
  requireFact(
    f.eligible &&
      f.policy &&
      f.credential === false &&
      (route === "managed" ? f.tenant_ok && f.compliant : f.managed === false),
    "route_blocked",
  );
  if (op === "choose_route") {
    requireFact(
      ["eligible", "awaiting"].includes(d.state) || d.route === route,
      "route_blocked",
    );
    d.route = route;
    if (d.state === "eligible") d.state = "awaiting";
    return ["route_chosen"];
  }
  requireFact(f.signed && f.compatible && f.integrity, "release_unverified");
  requireFact(d.state !== "withdrawn", "authority_revoked");
  const c = op === "approve_install" ? p.consent : d.consent;
  requireFact(
    c &&
      c.installation === d.id &&
      c.owner === d.owner &&
      c.purpose === "install" &&
      c.start <= at &&
      at < c.expires &&
      ["release", "config", "reporting"].every((k) => c[k] === f[k]),
    "consent_expired",
  );
  if (op === "approve_install") {
    Object.assign(d, {
      state: "preparing",
      consent: c,
      work: false,
      selected: {},
      qualified: {},
    });
    d.revision++;
    return ["install_approved", { stage: d.state }];
  }
  requireFact(
    (op === "resume_setup"
      ? d.state === "restart" && f.checkpoint
      : d.state === "preparing") &&
      f.dedicated &&
      f.preserved,
    "setup_blocked",
  );
  if (!f.restart && scope.profile === "linux")
    requireFact(f.wsl2 && f.ubuntu, "setup_blocked");
  d.state = f.restart ? "restart" : "qualifying";
  return [f.restart ? "restart_pending" : "prepared", { stage: d.state }];
}
function qualification(x) {
  const {
    device: d,
    r,
    f,
    at,
    scope: { profile },
  } = x;
  const t = f.test;
  requireFact(t, "qualification_missing");
  requireFact(
    ["ready", "qualifying"].includes(d.state) &&
      d.selected[r]?.profiles.includes(profile),
    "selection_missing",
  );
  requireFact(
    t.ring === r &&
      t.device === d.id &&
      t.profile === profile &&
      t.fixture === "harmless" &&
      t.expected === "ok" &&
      t.actual === "ok" &&
      t.limits &&
      t.refused &&
      t.returned &&
      t.isolation &&
      t.revision === f.runtime &&
      at < t.expires,
    "qualification_failed",
  );
  (d.qualified[r] ??= {})[profile] = t.revision;
  d.test_expiry ??= {};
  (d.test_expiry[r] ??= {})[profile] = t.expires;
  d.state = "ready";
  return ["qualified", { stage: "ready" }];
}
function directory(x) {
  const { op, p, f, state, r, ring, actor, at } = x;
  if (op === "provision") {
    const a = p.ring;
    requireFact(
      a.id === r &&
        (a.mode === "private"
          ? a.instance !== null
          : a.instance === null && a.data === "public"),
      "wrong_steward",
    );
    for (const [k, b] of Object.entries(state.rings)) {
      requireFact(
        k === r
          ? same(a, b)
          : a.source !== b.source && (!a.instance || a.instance !== b.instance),
        "wrong_steward",
      );
    }
    state.rings[r] = a;
    return ["provisioned", { identity: r }];
  }
  if (op === "invite") {
    const a = p.invitation;
    requireFact(
      !state.invites[p.invite] &&
        a.issuer === actor &&
        a.ring === r &&
        at < a.expires &&
        !a.used &&
        !a.revoked,
      "invitation_invalid",
    );
    state.invites[p.invite] = a;
    return ["invited"];
  }
  const m = state.memberships[r];
  if (op === "admit") {
    requireFact(
      m?.status === "pending" && ring.mode === "moderated" && f.steward_ok,
      "wrong_steward",
    );
    requireFact(m.terms === ring.terms, "terms_changed");
    m.status = "active";
    return ["admitted"];
  }
  requireFact(p.terms === ring.terms, "terms_changed");
  requireFact(
    !["suspended", "denied"].includes(m?.status),
    "authority_revoked",
  );
  if (ring.mode === "private" || op === "accept") {
    const a = state.invites[p.invite];
    requireFact(
      a &&
        a.issuer === ring.steward &&
        a.recipient === actor &&
        a.ring === r &&
        at < a.expires &&
        !a.revoked &&
        !a.used,
      "invitation_invalid",
    );
    a.used = true;
  }
  if (m?.status === "active" && m.terms === p.terms) return ["joined"];
  const pending = ring.mode === "moderated";
  state.memberships[r] = {
    person: actor,
    ring: r,
    status: pending ? "pending" : "active",
    terms: p.terms,
    generation: (m?.generation ?? 0) + 1,
    affiliated: true,
    expires: "9999-12-31T23:59:59Z",
  };
  return pending ? ["approval_pending", { stage: "pending" }] : ["joined"];
}
function active(x, r) {
  const m = x.state.memberships[r];
  requireFact(
    m &&
      m.person === x.device.person &&
      m.ring === r &&
      m.status === "active" &&
      m.affiliated,
    "authority_revoked",
  );
  requireFact(x.at < m.expires, "authority_expired");
  requireFact(m.terms === x.state.rings[r].terms, "terms_changed");
  return m;
}
function selection(x, r = x.r) {
  const {
    device: d,
    at,
    f,
    scope: { profile },
  } = x;
  const m = active(x, r),
    c = d.consent,
    a = d.selected[r],
    b = d.lease;
  requireFact(
    c && f.affiliated && d.state !== "withdrawn",
    "authority_revoked",
  );
  requireFact(
    c.start <= at &&
      at < c.expires &&
      c.owner === d.owner &&
      c.installation === d.id &&
      c.purpose === "install",
    "authority_expired",
  );
  requireFact(
    d.work &&
      a &&
      a.generation === m.generation &&
      a.profiles.includes(profile),
    "selection_missing",
  );
  requireFact(a.terms === m.terms, "terms_changed");
  requireFact(
    b.profile === "successor" && b.installation === d.id && b.rings.includes(r),
    "binding_missing",
  );
  requireFact(at < b.expires, "authority_expired");
  requireFact(
    d.state === "ready" &&
      f.runtime &&
      d.qualified[r]?.[profile] === f.runtime &&
      at < (d.test_expiry?.[r]?.[profile] ?? b.expires),
    "qualification_missing",
  );
  requireFact(
    x.state.rings[r].tier !== "managed" || d.tier === "managed",
    "release_denied",
  );
}
function capacity(d, f) {
  requireFact(
    f.enforced &&
      f.safe &&
      f.policy_limit &&
      f.quantum?.every((n) => n > 0) &&
      f.quantum[3] === 1,
    "limit_unsupported",
  );
  const cap = d.limit.map((v, i) => Math.min(v, f.safe[i], f.policy_limit[i]));
  const limits = Object.create(null);
  let allocated = 0;
  for (const [key, row] of Object.entries(d.selected)) {
    allocated += row.share;
    limits[key] = cap.map((v, i) => {
      if (i === 3) return Math.min(v, row.slots);
      const quantum = BigInt(f.quantum[i]);
      return Number(
        ((BigInt(v) * BigInt(row.share)) / 10000n / quantum) * quantum,
      );
    });
  }
  requireFact(allocated <= 10000, "invalid_plan");
  return { cap, limits };
}
function budget(x) {
  const { p, f, op, device: d, at, state } = x;
  const trial = structuredClone(d);
  if (p.plan) {
    const { entries, limit, window, zone, idle_only, battery_ok } = p.plan;
    const selected = Object.create(null);
    for (const row of entries) {
      const { ring, percent, slots, terms, generation, profiles, window } = row;
      requireFact(
        !selected[ring] &&
          window[0] < window[1] &&
          slots <= limit[3] &&
          new Set(profiles).size === profiles.length,
        "invalid_plan",
      );
      const m = active(x, ring);
      requireFact(
        terms === m.terms && generation === m.generation,
        "terms_changed",
      );
      requireFact(
        /^[0-9]{1,3}(?:\.[0-9]{1,2})?$/.test(percent),
        "invalid_plan",
      );
      const [whole, frac = ""] = percent.split(".");
      selected[ring] = {
        share: Number(whole + frac.padEnd(2, "0")),
        slots,
        terms,
        generation,
        profiles,
        window,
      };
    }
    requireFact(
      window[0] < window[1] && limit.every((n) => n > 0) && zone === f.zone,
      "invalid_plan",
    );
    Object.assign(trial, {
      selected,
      limit,
      window,
      zone,
      idle_only,
      battery_ok,
    });
  }
  const { cap, limits } = capacity(trial, f);
  if (p.plan && !same(cap, p.plan.limit)) stop("invalid_plan");
  if (op === "preview") {
    const combined = Object.values(limits).reduce(sum, zero());
    return [
      "previewed",
      {
        limits,
        unused: cap.map((v, i) => Math.max(0, v - combined[i])),
        zone: trial.zone,
        window: trial.window,
      },
    ];
  }
  requireFact(f.approved && p.plan && d.state !== "withdrawn", "forbidden");
  if (!d.online && !trial.pending.includes("host")) trial.pending.push("host");
  const prior = capacity(d, f).limits;
  for (const [k, v] of Object.entries(prior)) {
    if (!limits[k] || exceeds(v, limits[k])) {
      trial.controls[k] ??= { action: "reduce", until: at };
      invalidate(state, trial, [k], "reduce");
    }
    if (
      !limits[k] ||
      d.selected[k].terms !== trial.selected[k].terms ||
      d.selected[k].generation !== trial.selected[k].generation
    )
      delete trial.qualified[k];
  }
  trial.work = true;
  trial.revision++;
  if (!Object.values(trial.controls).some((c) => c.action === "reduce"))
    trial.applied = trial.revision;
  state.devices[d.id] = trial;
  return ["plan_approved", { selected: Object.keys(limits).sort() }];
}
function admission(x, a) {
  const { device: d, r, at, op, f, job, state } = x;
  const ctl = d.controls[r];
  if (ctl) {
    if (ctl.action === "reduce") wait("reconcile_pending");
    if (ctl.action !== "pause" || op !== "accept_result") wait("unavailable");
    requireFact(at < ctl.until, "authority_expired");
  }
  const ring = state.rings[r];
  if (
    ["patient", "secret", "restricted"].includes(a.classification) ||
    (a.classification === "private" &&
      (ring.mode !== "private" || d.tier !== "managed"))
  )
    stop("release_denied");
  const stages = [
    ["release", ring.source, "release_denied"],
    ["isolation", "host", "isolation_unproven"],
  ];
  if (op === "accept_result")
    stages.push(["result", "domain", "result_unverified"]);
  for (const [stage, issuer, reason] of stages) {
    const proof = (f.gates ?? []).filter((g) => g.stage === stage);
    requireFact(
      proof.length === 1 &&
        proof[0].issuer === issuer &&
        proof[0].passed &&
        proof[0].expires > at &&
        proof[0].attempt === job,
      reason,
    );
  }
  requireFact(f.enforced, "limit_unsupported");
  const prior = state.reservations[job];
  if (op === "reserve" && (prior || state.retired?.includes(job)))
    stop("request_conflict", "conflict");
  if (
    !d.online ||
    f.online === false ||
    f.zone !== d.zone ||
    (d.idle_only && !f.idle) ||
    (!d.battery_ok && f.battery !== false)
  )
    wait("unavailable");
  const local = state.offsets.filter(([start]) => start <= at).at(-1);
  if (!local) wait("unavailable");
  const minute =
    (Number(at.slice(11, 13)) * 60 +
      Number(at.slice(14, 16)) +
      local[1] +
      1440) %
    1440;
  for (const [lo, hi] of [d.window, d.selected[r].window])
    if (minute < lo || minute >= hi) wait("unavailable");
  const { cap, limits } = capacity(d, f);
  const usage = ledger(state, d.id);
  const charge = sum(a.charge, a.overhead);
  requireFact(charge.every((n) => n > 0) && charge[3] === 1, "invalid_plan");
  const delta =
    prior?.device === d.id && same(prior.attempt, a) ? zero() : charge;
  if (
    exceeds(sum(usage.device, delta), cap) ||
    exceeds(sum(usage.rings[r] ?? zero(), delta), limits[r])
  )
    wait("capacity_exhausted");
  return charge;
}
function transfer(x) {
  const { state, op, at, device: d, r, scope, f, ring, job } = x;
  if (op === "renew") {
    selection(x);
    if (!d.online || d.controls[r] || d.pending.length)
      wait("reconcile_pending");
    return ["renewed"];
  }
  const a = x.p.attempt,
    b = d.lease;
  requireFact(
    ring &&
      same(a, f.origin) &&
      a.device === d.id &&
      a.attempt === job &&
      a.ring === r &&
      a.profile === scope.profile &&
      a.source === ring.source &&
      a.tenant === ring.instance &&
      a.worker === b.worker &&
      a.destination === "result-" + r,
    "scope_mismatch",
  );
  requireFact(a.expires > at, "authority_expired");
  selection(x);
  const charge = admission(x, a);
  if (op === "dispatch") return ["dispatched"];
  if (op === "reserve") {
    const until = min(
      a.expires,
      b.expires,
      state.memberships[r].expires,
      d.consent.expires,
      d.test_expiry?.[r]?.[a.profile] ?? a.expires,
      ...f.gates.map((g) => g.expires),
    );
    state.reservations[job] = {
      attempt: a,
      device: d.id,
      ring: r,
      revision: d.revision,
      status: "reserved",
      cancelled: false,
      until,
      charge,
    };
    return ["reserved"];
  }
  const h = state.reservations[job];
  requireFact(
    h && h.device === d.id && h.ring === r && same(h.attempt, a),
    "scope_mismatch",
  );
  requireFact(!h.cancelled && at < h.until, "authority_revoked");
  if (op === "deliver") {
    requireFact(h.status === "reserved", "scope_mismatch");
    h.status = "running";
    return ["delivered"];
  }
  state.accepted ??= [];
  requireFact(
    h.status === "running" && !state.accepted.includes(job),
    "result_unverified",
  );
  state.accepted.push(job);
  return ["accepted"];
}
function cleanup(x) {
  const { state, job, op, device: d, r, p, f } = x;
  const h = state.reservations[job];
  requireFact(h?.device === d.id && h.ring === r, "scope_mismatch");
  if (!d.pending.includes(job)) d.pending.push(job);
  h.cancelled = true;
  if (op === "terminate") {
    if (h.status === "terminated") stop("request_conflict", "conflict");
    if (!f.terminated) wait("cleanup_pending");
    const bytes = p.retained ?? h.charge[2];
    requireFact(bytes <= h.charge[2], "invalid_plan");
    h.status = "terminated";
    h.charge = [0, 0, bytes, 0];
    d.stats ??= {};
    const m = (d.stats[r] ??= { jobs: 0, cpu_ms: 0, peak_memory: 0 });
    m.jobs++;
    m.cpu_ms += f.cpu_ms ?? 0;
    m.peak_memory = Math.max(m.peak_memory, f.peak_memory ?? 0);
    return ["terminated"];
  }
  if (h.status !== "terminated" || !f.reclaimed) wait("cleanup_pending");
  delete state.reservations[job];
  (state.retired ??= []).push(job);
  d.pending = d.pending.filter((k) => k !== job);
  return ["reclaimed"];
}
function invalidate(state, d, keys, op, at) {
  for (const [job, item] of Object.entries(state.reservations)) {
    if (
      item.device === d.id &&
      (keys.includes(item.ring) || op === "withdraw")
    ) {
      item.cancelled = true;
      if (!d.pending.includes(job)) d.pending.push(job);
    }
  }
  if (!d.online && !d.pending.includes("host")) d.pending.push("host");
  for (const k of keys) {
    if (op === "reduce") continue;
    if (op === "stop") d.controls[k] = { action: op, until: at };
    else {
      delete d.selected[k];
      delete d.qualified[k];
      delete d.controls[k];
    }
  }
}
function control(x) {
  const { op, f, state, at, p, device: d, r } = x;
  if (op === "reconcile") {
    if (!f.online || !f.confirmed) wait("reconcile_pending");
    if (d.pending.some((j) => j !== "host")) wait("cleanup_pending");
    d.online = true;
    d.applied = d.revision;
    d.pending = [];
    for (const k of Object.keys(d.controls))
      if (d.controls[k].action === "reduce") delete d.controls[k];
    return ["reconciled", { effective: true }];
  }
  if (op === "leave" || op === "suspend") {
    const m = state.memberships[r];
    requireFact(m, "authority_revoked");
    m.status = op === "leave" ? "left" : "suspended";
    for (const pc of Object.values(state.devices))
      if (pc.person === m.person && pc.selected[r]) {
        invalidate(state, pc, [r], op, at);
        pc.revision++;
      }
    return [m.status];
  }
  const keys = p.all || op === "withdraw" ? Object.keys(d.selected) : [r];
  if (op === "withdraw") {
    invalidate(state, d, keys, op, at);
    d.work = false;
    d.consent = null;
    d.state = "withdrawn";
  } else if (op === "disable" || op === "stop") {
    requireFact(d.selected[r], "selection_missing");
    invalidate(state, d, op === "disable" ? [r] : keys, op, at);
  } else if (op === "pause") {
    requireFact(d.selected[r] && p.until > at, "invalid_plan");
    for (const k of keys) {
      requireFact(!d.controls[k], "authority_revoked");
      d.controls[k] = { action: op, until: p.until };
      for (const hold of Object.values(state.reservations))
        if (hold.device === d.id && hold.ring === k)
          hold.until = min(hold.until, p.until);
    }
  } else {
    requireFact(
      d.online && !d.pending.length && f.approved && f.confirmed,
      "authority_revoked",
    );
    for (const k of keys) {
      requireFact(
        ["pause", "stop"].includes(d.controls[k]?.action),
        "authority_revoked",
      );
      selection(x, k);
      delete d.controls[k];
    }
  }
  d.revision++;
  return [
    {
      withdraw: "withdrawn",
      disable: "disabled",
      stop: "stopped",
      pause: "draining",
      resume: "resumed",
    }[op],
  ];
}
function usage(x) {
  const d = x.device,
    stats = d.stats ?? {},
    rings = ledger(x.state, d.id).rings;
  const keys =
    x.actor === d.owner
      ? Object.keys({ ...d.selected, ...stats, ...rings })
      : [x.r];
  const usage = Object.create(null);
  for (const k of keys) {
    const current = rings[k] ?? zero();
    const inactive = d.controls[k]?.action ?? (current[3] ? "busy" : "idle");
    usage[k] = record("usage", {
      current,
      inactive,
      storage: current[2],
      ...(stats[k] ?? { jobs: 0, cpu_ms: 0, peak_memory: 0 }),
    });
  }
  return ["usage_report", { usage }];
}
function handle(x) {
  const { op } = x;
  if (["discover", "verify", "link"].includes(op)) return identity(x);
  if (
    ["prepare", "resume_setup", "approve_install", "choose_route"].includes(op)
  )
    return install(x);
  if (op === "qualify") return qualification(x);
  if (["join", "invite", "admit", "accept", "provision"].includes(op))
    return directory(x);
  if (op === "preview" || op === "approve_plan") return budget(x);
  if (["dispatch", "deliver", "reserve", "renew", "accept_result"].includes(op))
    return transfer(x);
  if (["terminate", "reclaim"].includes(op)) return cleanup(x);
  if (op === "usage") return usage(x);
  if (
    [
      "pause",
      "withdraw",
      "stop",
      "disable",
      "resume",
      "leave",
      "suspend",
      "reconcile",
    ].includes(op)
  )
    return control(x);
  stop("unsupported");
}
function execute({ initial, events, case: family, variant }) {
  let committed = initial;
  const receipts = new Map();
  const steps = events.map(({ request, actor, at, facts: f }) => {
    const state = structuredClone(committed);
    const { operation: op, operation_id: key, payload: p, scope } = request;
    const { ring: r, attempt: job, device: id } = scope;
    const device = state.devices[id];
    const ctx = {
      op,
      p,
      scope,
      r,
      job,
      device,
      state,
      actor,
      at,
      f,
      ring: state.rings[r],
    };
    const write = !["usage", "preview", "discover"].includes(op);
    const previous = write && receipts.get(key);
    let allowed = false,
      visible = false,
      replayed = false,
      view = {},
      decision;
    try {
      requireFact(request.schema_version === version, "unsupported");
      authorize(ctx);
      allowed = true;
      visible = op !== "discover" && (op !== "usage" || actor === device.owner);
      if (previous) {
        if (actor !== previous.actor || !same(request, previous.request))
          stop("request_conflict", "conflict");
        replayed = true;
        decision = previous.decision;
      } else {
        requireFact(at >= state.clock, "authority_expired");
        if (write && device && device.revision !== request.expected_revision)
          stop("stale_revision", "conflict");
        for (const snapshot of [committed, state]) {
          const target = snapshot.devices[id];
          if (!target) continue;
          if (op === "qualify" && target.qualified[r])
            delete target.qualified[r][scope.profile];
          if (
            [
              "dispatch",
              "reserve",
              "deliver",
              "accept_result",
              "renew",
            ].includes(op)
          ) {
            if (f.online === false) target.online = false;
            if (f.affiliated === false && snapshot.memberships[r])
              snapshot.memberships[r].status = "suspended";
          }
        }
        const [reason, projection] = handle(ctx);
        view = projection ?? {};
        committed = state;
        decision = record("decision", {
          operation_id: key,
          reason,
          outcome: "allow",
          revision: visible ? (state.devices[id]?.revision ?? null) : null,
          effects: write ? [reason] : [],
          work_grants: Number(reason === "reserved"),
        });
      }
    } catch (error) {
      if (!(error instanceof Refused)) throw error;
      if (error.reason === "cleanup_pending") committed = state;
      decision = record("decision", {
        operation_id: key,
        reason: error.reason,
        outcome: error.outcome,
        revision: visible ? (committed.devices[id]?.revision ?? null) : null,
        effects: [],
        work_grants: 0,
      });
    }
    if (allowed && write && !previous)
      receipts.set(key, { actor, request, decision });
    if (at > committed.clock) committed.clock = at;
    return {
      decision,
      replayed,
      view,
      ...ledger(committed, id),
      pending: [...(committed.devices[id]?.pending ?? [])].sort(),
      bytes_released:
        !replayed && decision.reason === "delivered" ? p.attempt.size : 0,
      accepted_results: Number(!replayed && decision.reason === "accepted"),
    };
  });
  return record("report", { case: family, variant, steps });
}
let raw = "";
process.stdin.setEncoding("utf8");
for await (const chunk of process.stdin) raw += chunk;
process.stdout.write(JSON.stringify(execute(JSON.parse(raw))) + "\n");

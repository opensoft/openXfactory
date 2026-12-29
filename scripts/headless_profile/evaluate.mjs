// Standalone interpreter. Inputs supply all observations, time and policy.
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";

const outcomes = new Map([
  ["tracking", new Set(["poll", "retry", "stop", "refuse", "reconcile"])],
  ["worker", new Set(["send", "stop", "reconcile", "suspend", "request", "resolve", "verify"])],
]);

function assert(condition) {
  if (!condition) throw new Error("invalid");
}

function decode(bytes) {
  const text = new TextDecoder("utf-8", {fatal: true, ignoreBOM: true}).decode(bytes);
  // JSON.parse retains only the last repeated key. Count all member tokens first,
  // including escaped spellings, then require the same count in the parsed tree.
  const plain = text.replace(/"(?:\\.|[^"\\])*"/g, '""');
  assert(!/[-.eE]/.test(plain.replace(/true|false/g, "")));
  let count = (plain.match(/:/g) ?? []).length;
  const value = JSON.parse(text, (_key, item) => {
    if (item && typeof item === "object" && !Array.isArray(item)) count -= Object.keys(item).length;
    if (typeof item === "number") assert(Number.isInteger(item) && item >= 0 && item <= 2147483647);
    return item;
  });
  assert(count === 0);
  return value;
}

function keys(obj, expected) {
  assert(obj && typeof obj === "object" && !Array.isArray(obj));
  assert(Object.keys(obj).length === expected.length && expected.every(k => Object.hasOwn(obj, k)));
}

const numeric = kind => kind === "nat" || kind === "positive";
function accepts(kind, value) {
  if (Array.isArray(kind)) return kind.includes(value);
  if (numeric(kind)) return Number.isInteger(value) && value >= (kind === "nat" ? 0 : 1);
  return kind === "bool" && typeof value === "boolean";
}

function validate(doc, table) {
  keys(doc, ["edition", "kind", "schema_version", "state", "policy", "table", "nodes"]);
  assert(doc.edition === 1 && doc.schema_version === 1 && doc.kind === "decision-table");
  assert(doc.table === table);
  const types = new Map([...Object.entries(doc.state), ...Object.entries(doc.policy)]);
  assert(types.size === Object.keys(doc.state).length + Object.keys(doc.policy).length);
  for (const type of types.values()) {
    if (Array.isArray(type)) {
      assert(type.length && type.every(s => typeof s === "string") && new Set(type).size === type.length);
    } else assert(type === "bool" || numeric(type));
  }
  const graph = new Map(Object.entries(doc.nodes));
  const signatures = new Set();
  for (const row of graph.values()) {
    assert(Array.isArray(row) && row.length === 5);
    const [field, op, rhs, yes, no] = row;
    assert(yes !== no && types.has(field));
    signatures.add(JSON.stringify(row));
    const kind = types.get(field);
    if (op === "fits") {
      assert(numeric(kind) && Array.isArray(rhs) && rhs.length === 2);
      assert(rhs.every(k => numeric(types.get(k))));
    } else if (op === "eq") {
      if (typeof rhs === "string" && rhs.startsWith("$")) {
        assert(types.get(rhs.slice(1)) === kind);
      } else assert(accepts(kind, rhs));
    } else {
      assert((op === "lt" || op === "le") && numeric(kind));
      assert(rhs.startsWith("$") && numeric(types.get(rhs.slice(1))));
    }
  }
  assert(signatures.size === graph.size);
  // Both edges of every reachable predicate must terminate. Never use first-match precedence.
  const done = new Set(), active = new Set();
  function walk(id) {
    if (done.has(id)) return;
    if (!graph.has(id)) {
      assert(/^[a-z]+:[a-z][a-z-]*$/.test(id) && outcomes.get(table).has(id.split(":")[0]));
      return;
    }
    assert(!active.has(id));
    active.add(id);
    for (const edge of graph.get(id).slice(3)) walk(edge);
    active.delete(id);
    done.add(id);
  }
  walk("access");
  assert(done.size === graph.size);
  return graph;
}

function test([field, op, rhs], input) {
  const value = input.get(field);
  if (op === "fits") return value <= input.get(rhs[1]) - input.get(rhs[0]);
  const other = typeof rhs === "string" && rhs.startsWith("$") ? input.get(rhs.slice(1)) : rhs;
  switch (op) {
    case "eq": return value === other;
    case "lt": return value < other;
    case "le": return value <= other;
    default: throw new Error("predicate");
  }
}

let code = 2;
try {
  assert(process.argv.length === 2);
  const req = decode(readFileSync(0));
  keys(req, ["table", "edition", "digest", "state", "policy"]);
  const {table, edition, digest} = req;
  assert(outcomes.has(table) && edition === 1);
  const raw = readFileSync(new URL("./data/" + table + ".json", import.meta.url));
  assert(createHash("sha256").update(raw).digest("hex") === digest);
  code = 1;
  const doc = decode(raw);
  const graph = validate(doc, table);
  code = 2;
  const inputs = new Map();
  for (const section of ["policy", "state"]) {
    keys(req[section], Object.keys(doc[section]));
    for (const [name, type] of Object.entries(doc[section])) {
      const value = req[section][name];
      assert(accepts(type, value));
      inputs.set(name, value);
    }
  }
  code = 1;
  let id = "access";
  while (graph.has(id)) {
    const row = graph.get(id);
    id = test(row, inputs) ? row[3] : row[4];
  }
  const [decision, reason] = id.split(":");
  let delay = 0;
  if (decision === "poll" || decision === "retry") {
    delay = req.policy.delay;
    assert(delay <= req.policy.max_delay && delay <= req.policy.budget - req.state.elapsed);
  }
  console.log(JSON.stringify({table, edition, digest, decision, reason, delay, effects: 0}));
} catch {
  console.error(code === 1 ? "invalid table" : "invalid request or missing table");
  process.exitCode = code;
}

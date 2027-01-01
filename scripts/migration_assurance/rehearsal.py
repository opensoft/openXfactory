"""Rehearse a version transition without running scripts from either target tree."""
from __future__ import annotations

from datetime import date
import difflib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from ..frontmatter_strict import StrictFrontMatterError, strict_load
from .inventory import digest, git_environment, unique
from .shared_gate import completion, verifier

ROOT = Path(__file__).resolve().parents[2]
PIN = ROOT / "contracts/openspec-cli-pin.yaml"
SELECTOR = "XFACTORY_OPENSPEC_PIN_PATH"
ARTIFACT_FIELDS = {"version", "shasum", "integrity", "tarball", "lockfile",
                   "lockfile_integrity", "lockfile_packages"}


def save(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                    encoding="utf-8")


def _pin_policy(source, name):
    """Bind duplicate checks and the shared grammar to the same controlled bytes."""
    raw = verifier.controlled_file_bytes(source)
    try:
        manifest = strict_load(raw.decode(), str(source))
    except (StrictFrontMatterError, AttributeError, LookupError, OverflowError,
            RecursionError) as exc:
        raise ValueError(f"Invalid {name} pin: {exc}") from exc
    if not isinstance(manifest, dict) or not ARTIFACT_FIELDS <= manifest.keys():
        raise ValueError(f"Incomplete locked pin: {source}")

    # The gate treats some inline '#' text as citation content. PyYAML alone
    # can discard that content as a comment. Parse a private byte-for-byte
    # snapshot so a changing source cannot supply a different second reading.
    with tempfile.NamedTemporaryFile() as copy:
        copy.write(raw)
        copy.flush()
        try:
            parsed = verifier.read_pin(Path(copy.name))
        except verifier.PinRefusal as exc:
            raise ValueError(f"Cannot verify unchanged governance policy for {name}: {exc}") from exc
    if any(parsed.get(k) != manifest[k] for k in ("version", "lockfile", "integrity")):
        raise ValueError("The shared pin reader disagrees about the selected artifact")
    policy = tuple({k: v for k, v in doc.items() if k not in ARTIFACT_FIELDS}
                   for doc in (manifest, parsed))
    return manifest, policy, raw


def _pin_record(source, name, copy_to=None):
    try:
        manifest, policy, raw = _pin_policy(source, name)
        leaf = manifest["lockfile"]
        if not isinstance(leaf, str) or not leaf or Path(leaf).name != leaf:
            raise ValueError("The dependency lock must be a sibling of the manifest")
        lock = verifier.controlled_file_bytes(source.parent / leaf)
    except verifier.PinRefusal as exc:
        raise ValueError(f"Invalid {name} pin or lock: {exc}") from exc
    if copy_to is not None:
        # Install and validate only the bytes examined above. Reopening the
        # selected path between phases could silently switch policy mid-run.
        copy_to.parent.mkdir(parents=True, mode=0o700)
        for path, contents in ((copy_to, raw), (copy_to.parent / leaf, lock)):
            with path.open("xb") as stream:
                stream.write(contents)
            path.chmod(0o400)
            if path.read_bytes() != contents:
                raise ValueError(f"Incomplete {name} snapshot")
    return policy, {"version": manifest["version"], "manifest": digest(raw),
                    "lock": digest(lock), "integrity": manifest["integrity"]}


def pair(candidate: Path, copies=None):
    copies = copies or {}
    baseline_policy, baseline = _pin_record(PIN, "baseline", copies.get("baseline"))
    candidate_policy, revised = _pin_record(candidate, "candidate", copies.get("candidate"))
    if candidate_policy != baseline_policy or baseline["version"] == revised["version"]:
        raise ValueError("Use a distinct candidate with unchanged governance policy")
    return {"baseline": baseline, "candidate": revised}


def invoke(directory, command, cwd, env):
    directory.mkdir(parents=True)
    result = subprocess.run(
        [str(x) for x in command], cwd=cwd, env=env, stdin=subprocess.DEVNULL,
        capture_output=True, timeout=600,
    )
    (directory / "stdout").write_bytes(result.stdout)
    (directory / "stderr").write_bytes(result.stderr)
    (directory / "exit").write_text(str(result.returncode) + "\n")
    return result


def install(out, temp, name, source, pin):
    env = dict(git_environment(), OPENSPEC_TELEMETRY="0", NO_COLOR="1")
    path = temp / f"{name}.bin"
    env["GITHUB_PATH"] = str(path)
    # Bind both selectors to the same private manifest, including the baseline.
    env[SELECTOR] = str(source)
    result = invoke(out / "install" / name, [
        sys.executable, ROOT / "scripts/install-pinned-openspec-cli.py", "--pin", source,
    ], ROOT, env)
    if result.returncode:
        raise ValueError(f"{name} installer refused the artifact, see install/{name}")
    cli = Path(path.read_text().strip()) / "openspec"
    version = invoke(out / "version" / name, [cli, "--version"], temp, env)
    if version.returncode or version.stdout.decode().strip() != pin["version"]:
        raise ValueError(f"{name} version mismatch")
    env.pop("GITHUB_PATH")
    return cli, env


def _expected_items(tree):
    """Include every canonical spec, even files introduced by an archive."""
    expected = {("change", name) for name in active(tree)}
    problems = []
    specs = tree / "openspec/specs"
    for path in specs.rglob("spec.md"):
        if not path.is_file():
            continue
        capability = path.parent.relative_to(specs)
        if not capability.parts or any(part.startswith(".") for part in capability.parts):
            problems.append(f"Uncovered canonical spec {path.relative_to(tree).as_posix()}")
        else:
            expected.add(("spec", capability.as_posix()))
    return expected, sorted(problems)


def _item_result(item, out):
    kind, name, valid = item["type"], item["id"], item["valid"]
    if (kind not in ("change", "spec") or not isinstance(name, str)
            or not name.strip() or not isinstance(valid, bool)):
        raise ValueError(f"Invalid validation item in {out}")
    issues = item.get("issues", [])
    if not isinstance(issues, list) or not all(isinstance(issue, dict) for issue in issues):
        raise ValueError(f"Malformed validation issues for {kind}/{name} in {out}")
    # Strict mode in both CLIs treats warnings as failures. An informational
    # issue is the only level consistent with a successful strict item.
    if valid and any(str(issue.get("level")).upper() != "INFO" for issue in issues):
        raise ValueError(f"Contradictory valid result with blocking issue for {kind}/{name} in {out}")
    return kind, name, valid


def validate(out, tree, cli, env):
    expected, problems = _expected_items(tree)
    result = invoke(out, [cli, "validate", "--all", "--strict", "--json"], tree, env)
    body = json.loads(result.stdout, object_pairs_hook=unique)
    # CLI versions that report a root must have validated this disposable tree.
    if "root" in body:
        root = body["root"]
        if not isinstance(root, dict) or root.get("path") != str(tree.resolve()):
            raise ValueError(f"Unverifiable validation root in {out}")
    totals = body["summary"]["totals"]
    items = body["items"]
    if not isinstance(items, list) or not isinstance(totals, dict):
        raise ValueError(f"Malformed validation receipt in {out}")
    seen, failed = set(), []
    for item in items:
        kind, name, valid = _item_result(item, out)
        if (kind, name) in seen:
            problems.append(f"Duplicate {kind}/{name}")
        if item.get("skipped"):
            problems.append(f"Skipped {kind}/{name}")
        seen.add((kind, name))
        if not valid:
            failed.append([kind, name])
    counts = {"items": len(items), "passed": len(items) - len(failed), "failed": len(failed)}
    if (any(type(totals.get(k)) is not int or totals[k] != n for k, n in counts.items())
            or type(result.returncode) is not int or result.returncode != int(bool(failed))):
        raise ValueError(f"Unexpected strict validation result in {out}")
    if not items or totals.get("skipped") or body.get("skipped"):
        problems.append("Empty or skipped strict validation")
    problems.extend(f"Missing {kind}/{name}" for kind, name in sorted(expected - seen))
    problems.extend(f"Unexpected {kind}/{name}" for kind, name in sorted(seen - expected))
    return {"exit": result.returncode, "totals": totals, "failed": sorted(failed),
            "items": sorted(seen), "coverage_errors": problems}


def _regular_files(root):
    """Reject links and special files. Surface unreadable directories as incomplete."""
    pending = [root]
    while pending:
        with os.scandir(pending.pop()) as entries:
            for entry in entries:
                path = Path(entry.path)
                if entry.is_dir(follow_symlinks=False):
                    pending.append(path)
                    continue
                if not entry.is_file(follow_symlinks=False):
                    raise ValueError(f"Unexpected entry in rehearsal output: {path}")
                yield path


def _hashes(root, promoted=None):
    """Compare file digests and executable bits. Keep canonical bytes for archive diffs."""
    result = {}
    for path in _regular_files(root):
        data = path.read_bytes()
        key = path.relative_to(root).as_posix()
        result[key] = (digest(data), path.stat().st_mode & 0o111)
        if promoted is not None and key.startswith("openspec/specs/"):
            promoted[key.removeprefix("openspec/specs/")] = data
    return result


def _split_hashes(hashes, packet):
    """Only canonical bytes may change. Preserve packet contents and all modes."""
    unrelated, contents, executable = {}, {}, {}
    for path, value in hashes.items():
        if path.startswith(packet + "/"):
            contents[path[len(packet) + 1:]] = value
        elif path.startswith("openspec/specs/"):
            if value[1]:
                executable[path] = value[1]
        else:
            unrelated[path] = value
    return unrelated, contents, executable


def _archive_folder(name, payload, started, finished):
    # Dated IDs retain their original name. For a bare CLI invocation that
    # crosses local midnight, either observed day is a valid destination.
    expected = {name} if re.match(r"\d{4}-\d{2}-\d{2}-", name) else {
        f"{day.isoformat()}-{name}" for day in (started, finished)}
    folder = payload["archivedAs"]
    if payload["change"] != name or folder not in expected:
        raise ValueError(f"Unverifiable archive destination for {name}")
    return folder


def archive(out, tree, name, cli, env, initial=None):
    """Each change starts from an independent copy, even after a refusal."""
    if initial is None:
        initial = _hashes(tree)
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        shutil.copytree(tree / "openspec", root / "openspec")
        current = root / "openspec/changes" / name
        started = date.today()
        result = invoke(out / "archive", [cli, "archive", name, "--yes", "--json"], root, env)
        finished = date.today()
        receipt = {"exit": result.returncode}
        if result.returncode:
            return receipt, {}
        payload = json.loads(result.stdout, object_pairs_hook=unique)["archive"]
        folder = _archive_folder(name, payload, started, finished)
        receipt["archived_as"] = folder
        moved = root / "openspec/changes/archive" / folder
        collision = tree / "openspec/changes/archive" / folder
        if current.exists() or not moved.is_dir() or collision.exists():
            raise ValueError(f"Missing or colliding archive destination for {name}")
        promoted = {}
        final = _hashes(root, promoted)
        preserved, previous, modes = _split_hashes(initial, current.relative_to(root).as_posix())
        remaining, packet, revised = _split_hashes(final, moved.relative_to(root).as_posix())
        receipt["unrelated_drift"] = preserved != remaining
        receipt["packet_drift"] = sorted(
            k for k in previous.keys() | packet.keys() if previous.get(k) != packet.get(k))
        receipt["canonical"] = {k: final["openspec/specs/" + k][0] for k in promoted}
        receipt["canonical_mode_drift"] = sorted(
            k for k in modes.keys() | revised.keys() if modes.get(k) != revised.get(k))
        receipt["post_archive"] = validate(out / "post", root, cli, env)
        receipt["validation_drift"] = final != _hashes(root)
        return receipt, promoted


def archive_diff(left, right, target):
    changes = []
    diff = []
    for path in sorted(left.keys() | right.keys()):
        if left.get(path) == right.get(path):
            continue
        a = left.get(path, b"").decode(errors="backslashreplace").splitlines(True)
        b = right.get(path, b"").decode(errors="backslashreplace").splitlines(True)
        blank = (path in right and path in left and
                 [x for x in a if x.strip()] == [x for x in b if x.strip()])
        changes.append({"path": path, "blank_lines_only": blank})
        diff.extend(difflib.unified_diff(a, b, "a/" + path, "b/" + path))
    if changes:
        target.write_text("".join(diff))
    return changes


def active(tree):
    changes = tree / "openspec/changes"
    if not changes.is_dir():
        return set()
    names = {p.name for p in changes.iterdir()
             if p.is_dir() and p.name != "archive" and not p.name.startswith(".")}
    if any(not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name) for name in names):
        raise ValueError("Unsupported active change id")
    return names


def _archive_findings(report, name, label, result):
    if result["exit"]:
        report["blocks"].append([name, f"{label} archive refused"])
        return
    for field, detail in (("unrelated_drift", "altered unrelated history or customizations"),
                          ("packet_drift", "altered the archived packet"),
                          ("canonical_mode_drift", "altered canonical executable modes"),
                          ("validation_drift", "post-archive validation modified its input")):
        if result.get(field):
            report["blocks"].append([name, f"{label} {detail}"])
    post = result["post_archive"]
    for error in post.get("coverage_errors", []):
        report["blocks"].append([name, f"{label} post-archive coverage: {error}"])
    if post["exit"]:
        queue = "review" if label == "original" else "blocks"
        report[queue].append([name, f"{label} post-archive strict failure"])


def rehearse_archive(name, out, left, right, tools, report, snapshots=None):
    dest = out / "archives" / name
    rows = report["archives"][name] = {}
    outputs = {}
    cases = (("original", left, "baseline"), ("revised", right, "baseline"),
             ("candidate", right, "candidate"))
    for label, tree, version in cases:
        if not (tree / "openspec/changes" / name).is_dir():
            continue
        initial = snapshots[tree] if snapshots is not None else None
        result, outputs[label] = archive(dest / label, tree, name, *tools[version], initial)
        rows[label] = result
        _archive_findings(report, name, label, result)
    for a, b in (("original", "revised"), ("revised", "candidate")):
        if a not in rows or b not in rows or rows[a]["exit"] or rows[b]["exit"]:
            continue
        delta = archive_diff(outputs[a], outputs[b], dest / f"{a}-{b}.diff")
        rows[f"{a}_{b}_changes"] = delta
        if delta:
            key = "review"
            if b == "candidate" and any(not d["blank_lines_only"] for d in delta):
                key = "blocks"
            report[key].append([name, f"Compare {a} and {b} canonical archive outputs"])


def _validation_runs(location, tree, initial, source, identity, cli, env):
    """Raw and shared checks each get a fresh materialization of the same input."""
    with tempfile.TemporaryDirectory() as work:
        raw = Path(work)
        shutil.copytree(tree / "openspec", raw / "openspec")
        receipt = validate(location / "raw", raw, cli, env)
        receipt["raw_drift"] = initial != _hashes(raw)
    with tempfile.TemporaryDirectory() as work:
        shared = Path(work)
        shutil.copytree(tree / "openspec", shared / "openspec")
        gate_env = dict(env, GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="remote.origin.url",
                        GIT_CONFIG_VALUE_0=identity)
        # Git gives inherited -c options precedence over GIT_CONFIG_COUNT.
        gate_env.pop("GIT_CONFIG_PARAMETERS", None)
        gate = invoke(location / "shared", [
            sys.executable, "-I", ROOT / "scripts/migration_assurance/shared_gate.py",
            "--repo", shared, "--pin", source, "--all", "--no-cache",
        ], shared, gate_env)
        code = gate.returncode
        if type(code) is not int:
            raise ValueError(f"Incomplete shared gate in {location}")
        lines = gate.stdout.splitlines()
        complete = bool(lines) and lines[-1] == completion(shared, code).encode()
        if code in (0, 1) and not complete:
            raise ValueError(f"Incomplete shared gate in {location}: missing completion record")
        receipt["shared_completed"] = complete
        receipt["shared_gate"] = code
        receipt["shared_drift"] = initial != _hashes(shared)
    return receipt


def _validation_findings(report, label, name, receipt):
    for error in receipt.get("coverage_errors", ["Missing validation coverage receipt"]):
        report["blocks"].append([label, f"{name} validation coverage: {error}"])
    for run in ("raw", "shared"):
        if receipt[run + "_drift"]:
            report["blocks"].append([label, f"{name} {run} validation modified its input"])
    gate = receipt["shared_gate"]
    # Only an ordinary validation failure is expected on the unconverted
    # candidate corpus. Pin refusals and interrupted runs invalidate the check.
    expected = (label == "original" and name == "candidate"
                and receipt["exit"] == 1 and gate == 1
                and receipt.get("shared_completed") is True)
    if gate and not expected:
        report["blocks"].append([label, f"{name} shared gate exit {gate}"])
    if label == "revised" and name == "candidate" and receipt["exit"]:
        report["blocks"].append([label, "Candidate has raw strict failures"])
    elif receipt["exit"] and not gate:
        report["review"].append([label, f"{name} gate used existing dispositions"])


def rehearse(out, temp, left, right, candidate, identity, report):
    sources = {name: temp / "pins" / name / "manifest.yaml"
               for name in ("baseline", "candidate")}
    pins = report["pins"] = pair(candidate, sources)
    snapshots = {tree: _hashes(tree) for tree in (left, right)}
    tools = {}
    report["validation"] = {}
    for name, source in sources.items():
        tools[name] = install(out, temp, name, source, pins[name])
        for label, tree in (("original", left), ("revised", right)):
            location = out / "validation" / label / name
            receipt = _validation_runs(
                location, tree, snapshots[tree], source, identity, *tools[name])
            report["validation"][f"{label}_{name}"] = receipt
            _validation_findings(report, label, name, receipt)
    report["archives"] = {}
    changes = active(left) | active(right)
    if not changes:
        report["review"].append(["archives", "No active changes to rehearse"])
    for change in sorted(changes):
        rehearse_archive(change, out, left, right, tools, report, snapshots)
    if pair(candidate) != pins:
        raise ValueError("A pin or lock changed during rehearsal")

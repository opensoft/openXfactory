"""Rehearse a version transition without running scripts from either target tree."""
from __future__ import annotations

import difflib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from ..frontmatter_strict import strict_load
from .inventory import digest

ROOT = Path(__file__).resolve().parents[2]
PIN = ROOT / "contracts/openspec-cli-pin.yaml"
SELECTOR = "XFACTORY_OPENSPEC_PIN_PATH"
ARTIFACT_FIELDS = {"version", "shasum", "integrity", "tarball", "lockfile",
                   "lockfile_integrity", "lockfile_packages"}


def save(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                    encoding="utf-8")


def pair(candidate: Path):
    pins = {}
    for name, source in [("baseline", PIN), ("candidate", candidate)]:
        text = source.read_bytes()
        manifest = strict_load(text.decode(), str(source))
        if not isinstance(manifest, dict) or not ARTIFACT_FIELDS <= manifest.keys():
            raise ValueError(f"Incomplete locked pin: {source}")
        lock = source.parent / manifest["lockfile"]
        if lock.is_symlink() or lock.parent.resolve() != source.parent.resolve():
            raise ValueError("The dependency lock must be a sibling of the manifest")
        fixed = {k: v for k, v in manifest.items() if k not in ARTIFACT_FIELDS}
        if name == "baseline":
            policy = fixed
        elif fixed != policy or pins["baseline"]["version"] == manifest["version"]:
            raise ValueError("Use a distinct candidate with unchanged governance policy")
        pins[name] = {"version": manifest["version"], "manifest": digest(text),
                      "lock": digest(lock.read_bytes()), "integrity": manifest["integrity"]}
    return pins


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
    env = dict(os.environ, OPENSPEC_TELEMETRY="0", NO_COLOR="1")
    env.pop(SELECTOR, None)
    path = temp / f"{name}.bin"
    env["GITHUB_PATH"] = str(path)
    if name == "candidate":
        # Require the independently selected operator manifest, never a target file.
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


def validate(out, tree, cli, env):
    result = invoke(out, [cli, "validate", "--all", "--strict", "--json"], tree, env)
    body = json.loads(result.stdout)
    totals = body["summary"]["totals"]
    failed = sorted([item["type"], item["id"]] for item in body["items"] if not item["valid"])
    if (not totals["items"] or totals["items"] != len(body["items"])
            or totals["failed"] != len(failed)
            or totals["passed"] + totals["failed"] != totals["items"]
            or result.returncode != int(bool(failed))):
        raise ValueError(f"Unexpected strict validation result in {out.name}")
    return {"exit": result.returncode, "totals": totals, "failed": failed}


def files(root):
    result = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError("Unexpected link in archive output")
        if path.is_file():
            result[path.relative_to(root).as_posix()] = path.read_bytes()
    return result


def preserved_files(root, ignored):
    """Outside the addressed change and canonical specs, every byte is protected."""
    result = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError("Unexpected link in archive output")
        if (path.is_file() and not path.is_relative_to(root / "specs")
                and not path.is_relative_to(ignored)):
            result[path.relative_to(root).as_posix()] = digest(path.read_bytes())
    return result


def archive(out, tree, name, cli, env):
    """Each change starts from an independent copy, even after a refusal."""
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        shutil.copytree(tree / "openspec", root / "openspec")
        current = root / "openspec/changes" / name
        previous = files(current)
        preserved = preserved_files(root / "openspec", current)
        result = invoke(out / "archive", [cli, "archive", name, "--yes", "--json"], root, env)
        receipt = {"exit": result.returncode}
        if result.returncode:
            return receipt, {}
        payload = json.loads(result.stdout)["archive"]
        folder = payload["archivedAs"]
        if (payload["change"] != name or current.exists()
                or not re.fullmatch(r"\d{4}-\d\d-\d\d-" + re.escape(name), folder)):
            raise ValueError(f"Unverifiable archive destination for {name}")
        moved = root / "openspec/changes/archive" / folder
        if not moved.is_dir() or (tree / "openspec/changes/archive" / folder).exists():
            raise ValueError(f"Missing or colliding archive destination for {name}")
        packet = files(moved)
        receipt["unrelated_drift"] = preserved != preserved_files(root / "openspec", moved)
        receipt["packet_drift"] = sorted(
            k for k in previous.keys() | packet.keys() if previous.get(k) != packet.get(k))
        receipt["post_archive"] = validate(out / "post", root, cli, env)
        promoted = files(root / "openspec/specs")
        receipt["canonical"] = {k: digest(v) for k, v in promoted.items()}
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
    names = {p.name for p in changes.iterdir() if p.is_dir() and p.name != "archive"} if changes.exists() else set()
    if any(not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name) for name in names):
        raise ValueError("Unsupported active change id")
    return names


def rehearse_archive(name, out, left, right, tools, report):
    dest = out / "archives" / name
    rows = report["archives"][name] = {}
    outputs = {}
    cases = (("original", left, "baseline"), ("revised", right, "baseline"),
             ("candidate", right, "candidate"))
    for label, tree, version in cases:
        if not (tree / "openspec/changes" / name).is_dir():
            continue
        result, outputs[label] = archive(dest / label, tree, name, *tools[version])
        rows[label] = result
        if result["exit"]:
            report["blocks"].append([name, f"{label} archive refused"])
        elif result["unrelated_drift"]:
            report["blocks"].append([name, f"{label} altered unrelated history or customizations"])
        elif result["packet_drift"]:
            report["blocks"].append([name, f"{label} altered the archived packet"])
        elif label != "original" and result["post_archive"]["exit"]:
            report["blocks"].append([name, f"{label} post-archive strict failure"])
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


def rehearse(out, temp, left, right, candidate, identity, report):
    pins = report["pins"] = pair(candidate)
    tools = {}
    report["validation"] = {}
    for name, source in (("baseline", PIN), ("candidate", candidate)):
        cli, env = tools[name] = install(out, temp, name, source, pins[name])
        for label, tree in (("original", left), ("revised", right)):
            location = out / "validation" / label / name
            receipt = validate(location / "raw", tree, cli, env)
            gate_env = dict(env, GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="remote.origin.url",
                            GIT_CONFIG_VALUE_0=identity)
            gate = invoke(location / "shared", [
                sys.executable, ROOT / "scripts/validate-openspec-cli-pin.py",
                "--repo", tree, "--pin", source, "--all", "--no-cache",
            ], tree, gate_env)
            receipt["shared_gate"] = gate.returncode
            report["validation"][f"{label}_{name}"] = receipt
            if gate.returncode and (label == "revised" or name == "baseline"
                                     or not receipt["exit"]):
                report["blocks"].append([label, f"{name} shared gate exit {gate.returncode}"])
            if label == "revised" and name == "candidate" and receipt["exit"]:
                report["blocks"].append([label, "Candidate has raw strict failures"])
            elif receipt["exit"] and not gate.returncode:
                report["review"].append([label, f"{name} gate used existing dispositions"])
    report["archives"] = {}
    if not active(left) and not active(right):
        report["review"].append(["archives", "No active changes to rehearse"])
    for change in sorted(active(left) | active(right)):
        rehearse_archive(change, out, left, right, tools, report)
    if pair(candidate) != pins:
        raise ValueError("A pin or lock changed during rehearsal")

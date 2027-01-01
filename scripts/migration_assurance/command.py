"""Build and seal a local upgrade review bundle. Exit zero grants no approval."""

from __future__ import annotations

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from .inventory import compare, digest, git, snapshot, unique
from .rehearsal import ROOT, SELECTOR, rehearse, save


def behavior(path, report):
    if path is None:
        report["review"].append(["behavior", "Supply domain regression evidence"])
        return
    raw = path.read_bytes()
    data = json.loads(raw, object_pairs_hook=unique)
    cases = data["cases"]
    if (data["before"] != report["before"] or data["after"] != report["after"]
            or not isinstance(cases, dict) or not cases):
        raise ValueError("Missing behavior vectors or wrong commit pair")
    polarities = set()
    for name, case in cases.items():
        if (not name.strip() or case["kind"] not in ("positive", "negative")
                or not all(isinstance(case[k], str) and case[k].strip()
                           for k in ("before", "after", "expected"))):
            raise ValueError(f"Invalid behavioral vector {name}")
        polarities.add(case["kind"])
        if not case["before"] == case["after"] == case["expected"]:
            report["blocks"].append([name, "Behavior disagrees with expected verdict"])
    if len(polarities) != 2:
        raise ValueError("Supply both positive and negative behavioral vectors")
    report["behavior"] = {"sha256": digest(raw), "cases": cases}


def checksums(directory):
    result = {}
    for file in sorted(directory.rglob("*")):
        if file.is_symlink():
            raise ValueError("Linked evidence is not supported")
        if file.is_file() and file != directory / "checksums.json":
            result[file.relative_to(directory).as_posix()] = digest(file.read_bytes())
    return result


def verify(directory):
    manifest = directory / "checksums.json"
    if manifest.is_symlink() or checksums(directory) != json.loads(
            manifest.read_text(), object_pairs_hook=unique):
        raise ValueError("Evidence differs from checksums.json")
    report = json.loads((directory / "report.json").read_text())
    print("Evidence hashes match. Recorded verdict:", report["verdict"])
    return 0


def summarize(out, report):
    trace = report.pop("trace")
    save(out / "trace.json", trace)
    (out / "changes.diff").write_text("".join(report.pop("diff")))
    counts = Counter(f"{r['kind']} {r['status']}" for r in trace)
    report["trace_counts"] = dict(counts)
    verdict = "BLOCKED" if report["blocks"] else "REVIEW" if report["review"] else "CHECKED"
    report["verdict"] = verdict
    report["release_authorized"] = False
    save(out / "report.json", report)
    lines = ["# OpenSpec migration assurance", "", f"**{verdict}** · Human release decision required.",
             "", f"Compare `{report['before']}` with `{report['after']}`.",
             "", "[Full report](report.json) · [Trace](trace.json) · [Corpus diff](changes.diff)",
             "", "## Technical checks", ""]
    for label, receipt in report["validation"].items():
        totals = receipt["totals"]
        lines.append(f"- {label} · {totals['passed']}/{totals['items']} strict passes, "
                     f"shared gate exit {receipt['shared_gate']}")
    lines.append(f"- {len(report['archives'])} active change IDs examined")
    if "behavior" in report:
        lines.append(f"- {len(report['behavior']['cases'])} domain regression vectors compared")
    lines += ["", "## Requirement and scenario trace", ""]
    lines.extend(f"- {key} · {value}" for key, value in sorted(counts.items()))
    for section, title in (("blocks", "Blocking findings"), ("review", "Independent review")):
        lines += ["", f"## {title} ({len(report[section])})", ""]
        for subject, reason in report[section]:
            lines.append(f"- {subject} — {reason}")
    (out / "SUMMARY.md").write_text("\n".join(lines) + "\n")
    save(out / "checksums.json", checksums(out))
    print(verdict, len(report["blocks"]), "blocks,", len(report["review"]), "reviews")
    return {"CHECKED": 0, "REVIEW": 1, "BLOCKED": 1}[verdict]


def candidate_source(path: Path, repo: Path) -> Path:
    """Resolve trusted parent aliases without following the selected leaf."""
    source = path.parent.resolve(strict=True) / path.name
    if source.is_symlink() or not source.is_file():
        raise ValueError("Select a regular candidate manifest without a linked leaf")
    if source.is_relative_to(repo):
        raise ValueError("Select the candidate manifest outside the target checkout")
    return source


def _check_checkout(repo):
    """Bind the work tree and its Git directory before reading any evidence."""
    def resolve(*options):
        path = os.fsdecode(git(repo, "rev-parse", *options)).removesuffix("\n")
        return (repo / path).resolve(strict=True)

    entry = repo / ".git"
    if entry.is_symlink() or resolve("--show-toplevel") != repo:
        raise ValueError("Specify the top-level Git checkout")
    admin = resolve("--absolute-git-dir")
    if admin != resolve("--resolve-git-dir", ".git"):
        raise ValueError("Unexpected Git directory for checkout")
    if (admin / "commondir").is_file():
        # A linked worktree's admin directory points back to its own gitfile.
        pointer = (admin / "gitdir").read_text().removesuffix("\n")
        if (admin / pointer).resolve(strict=True) != entry:
            raise ValueError("Git directory belongs to another checkout")


def _checkout_origin(repo):
    """Select the checkout's own origin, including worktree and included config."""
    values = git(repo, "config", "--null", "--show-scope", "--get-all", "remote.origin.url")
    fields = values.removesuffix(b"\0").split(b"\0")
    for scope, url in reversed(list(zip(fields[::2], fields[1::2], strict=True))):
        if scope in (b"local", b"worktree"):
            return url.decode()
    raise ValueError("No repository or worktree origin")


def _review_origin(repo, identity):
    """Use an unambiguous fetch origin for the review-only lease comparison.

    config --get returns the last value. Git fetch uses the first and can
    expand insteadOf. Do not pass conflicting or rewritten identities on.
    """
    expected = identity.encode()
    configured = git(repo, "config", "--null", "--get-all", "remote.origin.url")
    if configured != expected + b"\0":
        return None
    effective = git(repo, "remote", "get-url", "--all", "origin")
    return identity if effective == expected + b"\n" else None


def compare_commits(args):
    repo = args.repo.resolve(strict=True)
    selected = os.environ.get(SELECTOR)
    if not selected:
        raise ValueError(f"Operator must select a diagnostic manifest via {SELECTOR}")
    candidate = candidate_source(Path(selected), repo)
    if candidate_source(args.candidate_pin, repo) != candidate:
        raise ValueError(f"Operator must select the same diagnostic manifest via {SELECTOR}")
    _check_checkout(repo)
    out = args.output.resolve()
    if any(out.is_relative_to(root) for root in (repo, ROOT, repo / ".git")):
        raise ValueError("Write evidence outside the factory and target checkouts")
    identity = _checkout_origin(repo)
    slug = re.search(r"[:/]([\w.-]+/[\w.-]+?)(?:\.git)?$", identity)
    if not slug:
        raise ValueError("Missing repository identity")
    out.mkdir(mode=0o700)
    with tempfile.TemporaryDirectory() as directory:
        temp = Path(directory)
        left, right = temp / "original", temp / "revised"
        a = snapshot(repo, args.before, left)
        b = snapshot(repo, args.after, right)
        save(out / "original.json", a)
        save(out / "revised.json", b)
        report = compare(a, b, left, right, origin=_review_origin(repo, identity))
        report.update(schema=1, repository=slug[1], before=a["commit"], after=b["commit"])
        report["tool"] = {p.relative_to(ROOT).as_posix(): digest(p.read_bytes())
                          for p in [*Path(__file__).parent.glob("*.py"),
                                    ROOT / "scripts/assure-openspec-migration.py",
                                    ROOT / "scripts/install-pinned-openspec-cli.py",
                                    ROOT / "scripts/validate-openspec-cli-pin.py",
                                    ROOT / "scripts/doc_health/__init__.py",
                                    ROOT / "scripts/doc_health/factory_checkout_paths.py",
                                    ROOT / "scripts/doc_health/release_tag_publication.py",
                                    ROOT / "scripts/doc_health/corpus.py",
                                    ROOT / "scripts/doc_health/lines.py",
                                    ROOT / "scripts/doc_health/packet_metadata.py",
                                    ROOT / "scripts/frontmatter_strict.py"]}
        behavior(args.behavior, report)
        rehearse(out, temp, left, right, candidate, slug[1] + ".git", report)
        return summarize(out, report)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    run = commands.add_parser("compare", help="Compare two committed trees and two verified CLIs")
    run.add_argument("--repo", type=Path, required=True)
    run.add_argument("--before", required=True)
    run.add_argument("--after", required=True)
    run.add_argument("--candidate-pin", type=Path, required=True)
    run.add_argument("--output", type=Path, required=True, help="Fresh external evidence directory")
    run.add_argument("--behavior", type=Path, help="Commit-bound regression results JSON")
    check = commands.add_parser("verify", help="Check evidence integrity only")
    check.add_argument("directory", type=Path)
    args = parser.parse_args(argv)
    try:
        return verify(args.directory) if args.action == "verify" else compare_commits(args)
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError) as exc:
        print(f"Incomplete assurance run: {exc}", file=sys.stderr)
        return 2

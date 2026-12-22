"""Trusted lane invocation recipe. No domain-nominated command, import or fallback."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys

from .document import parse, require
from .pins import git_files, resolve

CORE = (
    "check-inventory-consistency.py",
    "check-workflow-state-parity.py",
    "check-openxfactory-pin.py",
    "validate-client-identity-roster.py",
)
FIFTH = "check-headless-architecture.py"


def recipe(domain, released, profile, output):
    domain = Path(domain).resolve()
    for name in (*CORE, FIFTH):
        require(not (domain / "scripts" / name).exists(), "copied-check " + name)
    jobs = [
        [
            sys.executable,
            str(released / "scripts" / name),
            str(domain / "workflows" if index == 1 else domain),
        ]
        for index, name in enumerate(CORE)
    ]
    if profile is not None:
        jobs.append(
            [
                sys.executable,
                str(profile / "scripts" / FIFTH),
                "--domain",
                str(domain),
                "--declaration",
                str(domain / "headless/declaration.json"),
                "--target",
                str(domain / "headless/target.json"),
                "--output",
                str(output),
            ]
        )
    return jobs


def invoke(commands, runner=subprocess.run):
    require(
        [Path(job[1]).name for job in commands] in (list(CORE), [*CORE, FIFTH]), "missing-check"
    )
    for job in commands:
        result = runner(job, timeout=300, capture_output=True)
        require(result.returncode == 0, "failed " + Path(job[1]).name)
    if len(commands) == 5:
        directory = Path(commands[-1][-1])
        require(
            (directory / "report.json").is_file() and (directory / "scope.json").is_file(),
            "missing-evidence",
        )
        from .receipts import consume

        request = parse((directory / "scope.json").read_bytes())
        report = parse((directory / "report.json").read_bytes())
        consume(request, report, parse(Path(commands[-1][5]).read_bytes()))
        require(json.loads(result.stdout).get("run") == request["run"], "replayed-evidence")
    return len(commands)


def execute(
    domain, released, release_commit, declaration, required, approval, withdrawn, profile, output
):
    """Called by the lane after resolving the release checkout and adoption record."""
    path = domain / "headless/declaration.json"
    require(path.exists() == (declaration is not None), "missing-declaration")
    if declaration is not None:
        require(
            not path.is_symlink() and parse(path.read_bytes()) == declaration, "changed-declaration"
        )
        require(approval and approval.get("release") == release_commit, "incompatible-release")
        require(not output.exists(), "replayed-evidence")
    files = {}
    for name in CORE:
        path = released / "scripts" / name
        require(path.resolve() == path and path.is_file(), "missing-release-check")
        files["scripts/" + name] = hashlib.sha256(path.read_bytes()).hexdigest()
    corpus = "examples/client-identity-roster"
    released_paths = subprocess.check_output(
        [
            "git",
            "--no-replace-objects",
            "ls-tree",
            "-r",
            "--name-only",
            release_commit,
            "--",
            corpus,
        ],
        cwd=released,
        text=True,
    ).splitlines()
    local_paths = {
        p.relative_to(released).as_posix() for p in (released / corpus).rglob("*") if not p.is_dir()
    }
    require(local_paths == set(released_paths) and released_paths, "roster-corpus")
    for dependency in (
        *released_paths,
        "contracts/manifest.yaml",
        "contracts/schemas/xfactory-client-identity-roster.schema.yaml",
    ):
        path = released / dependency
        require(path.resolve() == path and path.is_file(), "missing-release-input")
        files[dependency] = hashlib.sha256(path.read_bytes()).hexdigest()
    require(
        isinstance(withdrawn, (set, frozenset)) and not withdrawn.intersection(files.values()),
        "withdrawn-release",
    )
    if declaration is not None:
        require(
            approval.get("release_manifest") == files["contracts/manifest.yaml"], "release-identity"
        )
    git_files(released, release_commit, files)
    selected = resolve(declaration, required, approval, withdrawn, profile)
    return invoke(recipe(domain, released, profile if selected else None, output))

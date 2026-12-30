"""The nightly on a caller's own runner, with an App that may only read.

The three inputs change nothing unless a caller sets them. The delivery step
runs here for real, against a local repository and a stand-in `gh`.
"""

from __future__ import annotations

import os
from pathlib import Path
import subprocess

import pytest
import yaml

WORKFLOW = (Path(__file__).resolve().parents[2]
            / ".github" / "workflows" / "doc-health-reusable.yml")
DELIVERY = "Commit report (deliver via rolling PR — ruleset 18962101)"
WRITE_TOKEN = ("${{ !inputs.read-only-app && steps.app-token.outputs.token "
               "|| github.token }}")


def load():
    return yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))


def step(name):
    (found,) = [s for s in load()["jobs"]["finalize"]["steps"]
                if s.get("name") == name]
    return found


def test_defaults_keep_the_hosted_nightly():
    inputs = load()[True]["workflow_call"]["inputs"]  # YAML 1.1 reads `on` as True
    assert inputs["runner"]["default"] == "ubuntu-latest"
    assert inputs["workers"]["default"] is True
    assert inputs["read-only-app"]["default"] is False


def test_every_job_uses_the_chosen_runner():
    assert {j["runs-on"] for j in load()["jobs"].values()} == {
        "${{ inputs.runner }}"}


def test_every_read_of_the_worker_switch_honours_the_input():
    text = WORKFLOW.read_text(encoding="utf-8")
    assert (text.count("vars.OMNIGENT_WORKER ==")
            == text.count("vars.OMNIGENT_WORKER == 'true' && inputs.workers }}")
            == 4)


def test_a_read_only_app_never_supplies_the_pushing_token():
    (checkout,) = [s for s in load()["jobs"]["finalize"]["steps"]
                   if str(s.get("uses", "")).startswith("actions/checkout@")]
    assert checkout["with"]["token"] == WRITE_TOKEN
    assert step(DELIVERY)["env"]["GH_TOKEN"] == WRITE_TOKEN


@pytest.mark.parametrize("name", [
    "Neutrality-drift lane commit-back (rolling PR; dormant until first scout run)",
    "Derive-possibles register commit-back (rolling PR; dormant until first lane persist)",
])
def test_a_read_only_app_delivers_to_no_other_repository(name):
    assert step(name)["if"] == "always() && !inputs.read-only-app"


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, text=True,
                          capture_output=True).stdout.strip()


@pytest.mark.parametrize("branch_only", ["true", "false"])
@pytest.mark.parametrize("open_pr", ["", "7"])
def test_delivery(tmp_path, branch_only, open_pr):
    origin, work, tools = (tmp_path / n for n in ("origin", "work", "bin"))
    git(tmp_path, "init", "-q", "--bare", "-b", "main", str(origin))
    git(tmp_path, "clone", "-q", str(origin), str(work))
    git(work, "config", "user.name", "t")
    git(work, "config", "user.email", "t@example.invalid")
    git(work, "switch", "-qc", "main")
    (work / "health").mkdir()
    (work / "health/old.md").write_text("old")
    git(work, "add", "-A")
    git(work, "commit", "-qm", "base")
    git(work, "push", "-q", "origin", "main", "main:doc-health/nightly")
    before = git(work, "rev-parse", "main")
    (work / "health/new.md").write_text("report")

    tools.mkdir()
    calls = tmp_path / "calls"
    fake = tools / "gh"
    fake.write_text('#!/bin/sh\necho "$1 $2" >> "$CALLS"\ncase "$1 $2" in\n'
                    '"repo view") echo main;;\n"pr list") echo "$OPEN";;\nesac\n')
    fake.chmod(0o755)
    subprocess.run(
        ["bash", "-e", "-c", step(DELIVERY)["run"]], cwd=work, check=True,
        env={"PATH": f"{tools}:{os.environ['PATH']}", "HOME": str(tmp_path),
             "CALLS": str(calls), "OPEN": open_pr, "BRANCH_ONLY": branch_only,
             "GITHUB_REPOSITORY": "o/r", "RUN_DATE": "2026-12-30",
             "NEW_COUNT": "1", "RUN_URL": "u", "DISPATCH_TOKEN": "d",
             "RUNNER_TEMP": str(tmp_path)})

    assert git(origin, "show", "doc-health/nightly:health/new.md") == "report"
    assert git(origin, "rev-parse", "main") == before
    expected = ["repo view", "pr list"]
    if branch_only == "false":
        expected += [] if open_pr else ["pr create", "pr comment"]
        expected += ["pr merge", "workflow run"]
    assert calls.read_text().splitlines() == expected

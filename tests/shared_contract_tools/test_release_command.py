"""The release command checks a release as the Hermes command does (FR-005).

`separate-shared-contract-tools` gives `scripts/validate-contract-release.py`
three subcommands that need no contract family's code:

| Subcommand           | In `scripts/validate-hermes-runtime-contracts.py`  |
| -------------------- | -------------------------------------------------- |
| `verify-candidate`   | `--require-candidate`                              |
| `verify-realization` | `--require-realization`                            |
| `verify-factories`   | `--domain-repo` or `--domain-repo-root` alone      |

Both commands run here on the same synthetic Git repositories, built with the
helpers of the Hermes release and supported factories tests, and on a folder
that is not a Git repository. The Hermes command also checks its own contracts
there, and on these repositories it always reports exactly one finding about
them, `HRC-CATALOG-INVALID`, which is not a dependency failure. Outside Git it
stops before them. So the comparison keeps only the release, factory and
repository findings, chosen by code prefix, and compares the meaning of the
exit code: pass, findings or a dependency failure.

Every invocation runs once, side by side, before the first test reads it.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import json
import os
from pathlib import Path
import subprocess
import sys
import textwrap

import pytest

from scripts.contract_release.domain_regression import INVENTORY_PATH as FACTORIES_LIST
from tests.hermes_runtime_contracts import support
from tests.hermes_runtime_contracts.test_domain_regression import _build_denominator
from tests.hermes_runtime_contracts.test_release_inventory import (
    _bare_origin,
    _commit_all,
    _git,
    _repo_with_committed_inventory,
    _synthetic_repo,
)
from tests.shared_contract_tools.test_boundaries import (
    FILE_RECORDER,
    _is_family,
    is_family_file,
    repository_files,
)

ROOT = Path(__file__).resolve().parents[2]
RELEASE_COMMAND = ROOT / "scripts/validate-contract-release.py"
HERMES_COMMAND = ROOT / "scripts/validate-hermes-runtime-contracts.py"
TAG = "contract-v2.0"

# The release, factory and repository findings. Everything else the Hermes
# command reports is about its own contracts.
SHARED_PREFIXES = (
    "HGR-RELEASE-",
    "HGR-REGRESSION-",
    "HRC-DOMAIN-RESOLVER-",
    "HRC-RESOLVER-MAPPING-",
    "HRC-REPO-NOT-AVAILABLE",
)
HERMES_ONLY = ["HRC-CATALOG-INVALID"]
NOT_A_REPOSITORY = "not-a-repository"  # a plain folder, outside any Git repository
MEANING = {0: "pass", 1: "findings", 2: "dependency"}

# Stand-ins for paths that exist only once the repositories are built.
FACTORIES = "<factories>"  # a mirror root holding every supported factory
NOWHERE = "<nowhere>"  # a mirror root holding none of them
MAPPED = "<mapped>"  # one --domain-repo REPO=CHECKOUT per supported factory
MALFORMED = ["--domain-repo", "not-a-mapping"]

# name: (repository, Hermes options, release options, release codes, meaning)
COMPARED = {
    "candidate passes": (
        "passing",
        ["--require-candidate", "--domain-repo-root", FACTORIES],
        ["verify-candidate", "--domain-repo-root", FACTORIES],
        [],
        "pass",
    ),
    "candidate fails in the release and a factory": (
        "failing",
        ["--require-candidate", "--domain-repo-root", FACTORIES],
        ["verify-candidate", "--domain-repo-root", FACTORIES],
        ["HGR-REGRESSION-DIGEST-MISMATCH", "HGR-RELEASE-DIGEST-MISMATCH"],
        "findings",
    ),
    # The factories cannot be found here, so a check of them would be exit 2.
    "candidate without an inventory stops before the factories": (
        "unrealized",
        ["--require-candidate", "--domain-repo-root", NOWHERE],
        ["verify-candidate", "--domain-repo-root", NOWHERE],
        ["HGR-RELEASE-INVENTORY-MISSING"],
        "findings",
    ),
    "realization passes with repeated mappings": (
        "passing",
        ["--require-realization", MAPPED],
        ["verify-realization", MAPPED],
        [],
        "pass",
    ),
    "realization fails without a published tag": (
        "failing",
        ["--require-realization", "--domain-repo-root", FACTORIES],
        ["verify-realization", "--domain-repo-root", FACTORIES],
        [
            "HGR-REGRESSION-DIGEST-MISMATCH",
            "HGR-RELEASE-DIGEST-MISMATCH",
            "HGR-RELEASE-TAG-MISSING",
        ],
        "findings",
    ),
    "factories pass": (
        "passing",
        ["--domain-repo-root", FACTORIES],
        ["verify-factories", "--domain-repo-root", FACTORIES],
        [],
        "pass",
    ),
    "factories fail": (
        "failing",
        ["--domain-repo-root", FACTORIES],
        ["verify-factories", "--domain-repo-root", FACTORIES],
        ["HGR-REGRESSION-DIGEST-MISMATCH"],
        "findings",
    ),
}
# check: (its Hermes options, its passing case above)
CHECKS = {
    "candidate": (["--require-candidate"], "candidate passes"),
    "realization": (["--require-realization"], "realization passes with repeated mappings"),
    "factories": ([], "factories pass"),
}


def _dependency_cases() -> dict[str, tuple]:
    cases: dict[str, tuple] = {}
    for check, (hermes, _) in CHECKS.items():
        subcommand = f"verify-{check}"
        if hermes:
            # The Hermes command checks no factories in its standard mode, so
            # it has no missing resolver to compare with `verify-factories`.
            cases[f"{check} without a resolver"] = (
                "passing",
                hermes,
                [subcommand],
                ["HRC-DOMAIN-RESOLVER-REQUIRED"],
                "dependency",
            )
        cases[f"{check} with a malformed mapping"] = (
            "passing",
            [*hermes, *MALFORMED],
            [subcommand, *MALFORMED],
            ["HRC-RESOLVER-MAPPING-INVALID"],
            "dependency",
        )
        cases[f"{check} with an unavailable factory repository"] = (
            "passing",
            [*hermes, "--domain-repo-root", NOWHERE],
            [subcommand, "--domain-repo-root", NOWHERE],
            ["HGR-REGRESSION-DEPENDENCY"],
            "dependency",
        )
        cases[f"{check} outside a Git repository"] = (
            NOT_A_REPOSITORY,
            [*hermes, "--domain-repo-root", FACTORIES],
            [subcommand, "--domain-repo-root", FACTORIES],
            ["HRC-REPO-NOT-AVAILABLE"],
            "dependency",
        )
    return cases


COMPARED.update(_dependency_cases())

# name: (repository, release options, code)
RELEASE_ONLY = {
    "factories without a resolver": (
        "passing",
        ["verify-factories"],
        "HRC-DOMAIN-RESOLVER-REQUIRED",
    ),
    # The Hermes command stops here with a traceback, so there is nothing to
    # compare with.
    "candidate with a member absent at the commit": (
        "member-absent",
        ["verify-candidate", "--domain-repo-root", FACTORIES],
        "HRC-CONTENT-PATH-ABSENT",
    ),
}

# The older subcommands keep reporting a folder outside Git on standard error.
OLDER_OUTSIDE_GIT = {
    "build": ["build", "--tag", TAG, "--output", "inventory.yaml"],
    "verify-commit": ["verify-commit", "--commit", "HEAD"],
    "verify-promotion": [
        "verify-promotion", "--commit", "HEAD", "--remote", "origin", "--tag", TAG
    ],
    "verify-tag": ["verify-tag", "--remote", "origin", "--tag", TAG],
}

_PROBE = FILE_RECORDER + textwrap.dedent(
    """
    import contextlib, importlib.util, io, json, sys
    from pathlib import Path

    command_path = Path(sys.argv[1])
    # As the release command runs: its own folder first.
    sys.path.insert(0, str(command_path.parent))
    spec = importlib.util.spec_from_file_location("release_command", command_path)
    command = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(command)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        exit_code = command.main(sys.argv[2:])
    print(json.dumps({"exit_code": exit_code, "output": output.getvalue(),
                      "modules": sorted(sys.modules), "files": ran_files()}))
    """
)


def _run(arguments: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    # No ambient GIT_* variable may point a command at another repository.
    environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    return subprocess.run(
        [sys.executable, *arguments],
        capture_output=True,
        text=True,
        cwd=cwd,
        env=environment,
        timeout=120,
        check=False,
    )


def _with_factories_list(repo: Path, factories: dict) -> None:
    support.write_yaml(repo / FACTORIES_LIST, factories)
    _commit_all(repo, "record the supported factories")


def _publish(repo: Path, work: Path, *, tag: bool) -> None:
    _git(repo, "remote", "add", "origin", str(_bare_origin(work, f"{repo.name}.git")))
    _git(repo, "push", "--quiet", "origin", "main")
    if tag:
        _git(repo, "-c", "tag.gpgSign=false", "tag", "-a", TAG, "-m", "release")
        _git(repo, "push", "--quiet", "origin", TAG)


def _build(work: Path) -> tuple[dict[str, Path], dict[str, list[str]]]:
    """The synthetic repositories, and what stands in for each placeholder."""
    factories, checkouts, repos = _build_denominator(work / "factories")
    broken = deepcopy(factories)
    broken["entries"][0]["stack_digest"] = "sha256:" + "0" * 64

    passing, _ = _repo_with_committed_inventory(work, "passing", TAG)
    _with_factories_list(passing, factories)
    _publish(passing, work, tag=True)

    # A member changes after its inventory was recorded, and one factory's
    # recorded digest is wrong. The tag is never published.
    failing, _ = _repo_with_committed_inventory(work, "failing", TAG)
    (failing / "contracts/hermes-runtime/example-record.schema.yaml").write_text(
        "kind: changed\n", encoding="utf-8"
    )
    _with_factories_list(failing, broken)
    _publish(failing, work, tag=False)

    unrealized, _ = _synthetic_repo(work, "unrealized")
    _with_factories_list(unrealized, factories)

    absent, _ = _repo_with_committed_inventory(work, "member-absent", TAG)
    _git(absent, "rm", "--quiet", "requirements/hermes-runtime-contracts.in")
    _with_factories_list(absent, factories)

    nowhere = work / "nowhere"
    nowhere.mkdir()
    outside = work / NOT_A_REPOSITORY
    outside.mkdir()
    mapped = []
    for repository, checkout in sorted(repos.items()):
        mapped += ["--domain-repo", f"{repository}={checkout}"]
    repositories = {
        "passing": passing,
        "failing": failing,
        "unrealized": unrealized,
        "member-absent": absent,
        NOT_A_REPOSITORY: outside,
    }
    stand_ins = {FACTORIES: [str(checkouts)], NOWHERE: [str(nowhere)], MAPPED: mapped}
    return repositories, stand_ins


@pytest.fixture(scope="module")
def runs(tmp_path_factory: pytest.TempPathFactory) -> dict[tuple, subprocess.CompletedProcess[str]]:
    work = tmp_path_factory.mktemp("release-command")
    repositories, stand_ins = _build(work)

    def expand(options: list[str]) -> list[str]:
        return [part for option in options for part in stand_ins.get(option, [option])]

    planned: dict[tuple, list[str]] = {}
    for name, (repository, hermes, release, _, _) in COMPARED.items():
        repo = str(repositories[repository])
        for output in ("text", "json"):
            json_option = ["--json"] if output == "json" else []
            planned[("hermes", name, output)] = [
                str(HERMES_COMMAND), "--repo", repo, *expand(hermes), *json_option
            ]
            planned[("release", name, output)] = [
                str(RELEASE_COMMAND), "--repo", repo, *expand(release), *json_option
            ]
    for name, (repository, release, _) in RELEASE_ONLY.items():
        repo = str(repositories[repository])
        for output in ("text", "json"):
            json_option = ["--json"] if output == "json" else []
            planned[("release", name, output)] = [
                str(RELEASE_COMMAND), "--repo", repo, *expand(release), *json_option
            ]
    for check, (_, passing_case) in CHECKS.items():
        repository, _, release, _, _ = COMPARED[passing_case]
        planned[("probe", check)] = [
            "-c", _PROBE, str(RELEASE_COMMAND),
            "--repo", str(repositories[repository]), *expand(release),
        ]
        planned[("help", check)] = [str(RELEASE_COMMAND), f"verify-{check}", "--help"]
    planned[("help",)] = [str(RELEASE_COMMAND), "--help"]
    for name, options in OLDER_OUTSIDE_GIT.items():
        planned[("older", name)] = [
            str(RELEASE_COMMAND), "--repo", str(repositories[NOT_A_REPOSITORY]), *options, "--json"
        ]

    with ThreadPoolExecutor(max_workers=min(16, os.cpu_count() or 2)) as pool:
        futures = {key: pool.submit(_run, arguments, work) for key, arguments in planned.items()}
        return {key: future.result() for key, future in futures.items()}


def _payload(result: subprocess.CompletedProcess[str]) -> dict:
    assert result.stderr == "", result.stderr
    payload = json.loads(result.stdout)
    assert payload["exit_code"] == result.returncode
    assert payload["status"] == ("pass" if result.returncode == 0 else "error")
    return payload


def _shared(findings: list[dict]) -> list[tuple[str, str, str, str]]:
    return [
        (item["code"], item["severity"], item["path"], item["message"])
        for item in findings
        if item["code"].startswith(SHARED_PREFIXES)
    ]


def _shared_lines(result: subprocess.CompletedProcess[str]) -> list[str]:
    assert result.stderr == "", result.stderr
    return [line for line in result.stdout.splitlines() if line.startswith(SHARED_PREFIXES)]


def _hermes_meaning(returncode: int, shared: list) -> str:
    # The Hermes command's own finding is always an error, so it never exits 0
    # here, and its exit code 2 can only come from the shared findings.
    assert returncode in (1, 2), returncode
    return "dependency" if returncode == 2 else "findings" if shared else "pass"


@pytest.mark.parametrize("name", sorted(COMPARED))
def test_both_commands_give_the_same_release_and_factory_findings(
    runs: dict, name: str
) -> None:
    repository, _, release_options, codes, meaning = COMPARED[name]
    hermes = _payload(runs[("hermes", name, "json")])
    release = _payload(runs[("release", name, "json")])

    hermes_only = [
        item["code"] for item in hermes["findings"] if not item["code"].startswith(SHARED_PREFIXES)
    ]
    assert hermes_only == ([] if repository == NOT_A_REPOSITORY else HERMES_ONLY)
    assert all(item["case_id"] == "" for item in hermes["findings"])
    assert release["command"] == release_options[0]

    shared = _shared(release["findings"])
    assert shared == _shared(hermes["findings"])
    assert len(shared) == len(release["findings"])
    assert sorted(code for code, _, _, _ in shared) == codes

    hermes_text = runs[("hermes", name, "text")]
    release_text = runs[("release", name, "text")]
    assert _shared_lines(release_text) == _shared_lines(hermes_text)
    assert len(_shared_lines(release_text)) == len(shared)
    if meaning == "pass":
        assert release_text.stdout == f"release {release_options[0]}: pass\n"

    for result in (runs[("hermes", name, "json")], hermes_text):
        assert _hermes_meaning(result.returncode, shared) == meaning
    for result in (runs[("release", name, "json")], release_text):
        assert MEANING[result.returncode] == meaning


@pytest.mark.parametrize("name", sorted(RELEASE_ONLY))
def test_a_dependency_failure_is_a_finding_with_exit_two(runs: dict, name: str) -> None:
    _, release_options, code = RELEASE_ONLY[name]
    payload = _payload(runs[("release", name, "json")])
    assert payload["command"] == release_options[0]
    assert [(item["code"], item["path"]) for item in payload["findings"]] == [(code, "mode")]
    text = runs[("release", name, "text")]
    assert text.returncode == 2 and text.stderr == ""
    assert text.stdout.startswith(f"{code} error path=mode: ")


@pytest.mark.parametrize("name", sorted(OLDER_OUTSIDE_GIT))
def test_an_older_subcommand_keeps_its_error_outside_git(runs: dict, name: str) -> None:
    result = runs[("older", name)]
    assert (result.returncode, result.stdout) == (2, "")
    assert result.stderr == "validate-contract-release: repository is not an available Git root\n"


@pytest.mark.parametrize("check", sorted(CHECKS))
def test_a_new_subcommand_loads_no_family_code(runs: dict, check: str) -> None:
    result = runs[("probe", check)]
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout.splitlines()[-1])
    assert (report["exit_code"], report["output"]) == (0, f"release verify-{check}: pass\n")
    loaded = set(report["modules"])
    # It ran the release tools, and the supported factories check among them.
    tools = {"scripts.contract_release.release", "scripts.contract_release.domain_regression"}
    assert tools <= loaded
    assert sorted(name for name in loaded if _is_family(name)) == []
    # The files of the modules that ran, also those loaded by path.
    files = repository_files(report["files"])
    assert "scripts/contract_release/release.py" in files
    assert [path for path in files if is_family_file(path)] == []


def test_help_names_the_new_subcommands_and_their_options(runs: dict) -> None:
    overview = runs[("help",)]
    assert overview.returncode == 0, overview.stderr
    for check in CHECKS:
        assert f"verify-{check}" in overview.stdout
        result = runs[("help", check)]
        assert result.returncode == 0, result.stderr
        for option in ("--domain-repo REPO=CHECKOUT", "--domain-repo-root DIR", "--json"):
            assert option in result.stdout

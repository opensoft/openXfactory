"""Each contract family's checkers give the same result with only its own files.

The ratified requirement "A shared file is registered before a component copies
it" (`separate-shared-contract-tools`) asks for this test. For each family in
`families.yaml` it builds a folder that holds only:

* the family's own tracked files;
* every file that has a `sha256` row in `contracts/manifest.yaml` and belongs
  to no family. A row with `needed_by_families` is added only for the families
  it names;
* an empty `scripts/__init__.py`;
* the family's exceptions, and its stand-ins with their components.

The folder, and each submodule in it that holds a copied file, is a Git
repository with the copied files committed. Each command of the family runs
there and in the full repository. It must pass in the full repository, since a
failure there proves nothing. Standard output, standard error and the exit
code must be the same, apart from folder names and temporary paths. Then, for
each exception, the commands run once more without that file, and at least one
of them must give a different result. Otherwise the exception is no longer
needed.

Only tracked files are copied. The full repository runs each command once, and
all runs share one pool of workers, one per processor.
"""

from __future__ import annotations

import concurrent.futures
import difflib
import functools
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
from dataclasses import dataclass, field
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
FAMILY_LIST = Path(__file__).with_name("families.yaml")

# The 15 shared files that `separate-shared-contract-tools` registers. Each row
# must name the families that need the file.
REGISTERED_FOR_FAMILIES = (
    "scripts/contract_files/__init__.py",
    "scripts/contract_files/loader.py",
    "scripts/contract_files/content.py",
    "scripts/validate-domain-ontology.py",
    "scripts/test-semantic-context.py",
    "contracts/domain-ontology/examples/pilots/medx/package.yaml",
    "contracts/domain-ontology/examples/negative/binding-package-mismatch.yaml",
    "contracts/domain-ontology/core/sources.yaml",
    "scripts/ontology-compile-context.py",
    "scripts/standards_body_registry.py",
    "contracts/policies/standards-bodies.yaml",
    "scripts/signed_execution_chain/__init__.py",
    "scripts/signed_execution_chain/canonical.py",
    "scripts/signed_execution_chain/ed25519.py",
    "scripts/validate-domain-factory.py",
)
FAMILY_KEYS = {"files", "commands", "exceptions", "stand_ins"}
COMMAND_TIMEOUT = 240
OUTPUT_TAIL = 20  # lines shown of a command that fails in the full repository

# Git runs here without the user's or the system's configuration, with a fixed
# identity and date, so the folders are the same on every computer.
GIT = (
    "git",
    "-c", "user.name=run-alone",
    "-c", "user.email=run-alone@example.invalid",
    "-c", "commit.gpgsign=false",
    "-c", "core.hooksPath=" + os.devnull,
    "-c", "init.defaultBranch=main",
    "-c", "advice.addEmbeddedRepo=false",
)
_GIT_STATE = (
    "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE",
    "GIT_CEILING_DIRECTORIES", "GIT_CONFIG", "GIT_CONFIG_PARAMETERS",
    "GIT_CONFIG_COUNT",
)


def _git_env(hermetic: bool) -> dict[str, str]:
    env = {key: value for key, value in os.environ.items() if key not in _GIT_STATE}
    env["GIT_TERMINAL_PROMPT"] = "0"
    if hermetic:
        env.update(
            GIT_CONFIG_GLOBAL=os.devnull,
            GIT_CONFIG_NOSYSTEM="1",
            GIT_AUTHOR_DATE="2000-01-01T00:00:00+0000",
            GIT_COMMITTER_DATE="2000-01-01T00:00:00+0000",
        )
    return env


def _git(cwd: Path, *args: str, hermetic: bool = True) -> str:
    """Run Git. Folders this test makes get no outside configuration at all.

    The repository itself is read with the normal configuration, which may
    mark the checkout as a safe directory.
    """
    done = subprocess.run(
        [*GIT, *args], cwd=cwd, env=_git_env(hermetic), capture_output=True, text=True, check=False
    )
    if done.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed in {cwd}: {done.stderr.strip()}")
    return done.stdout


def _command_env() -> dict[str, str]:
    """The same environment for both runs, without paths into this repository.

    A `PYTHONPATH` entry inside the repository would let the separate folder
    import files that were not copied into it.
    """
    env = {key: value for key, value in os.environ.items() if key not in _GIT_STATE}
    kept = []
    for entry in env.get("PYTHONPATH", "").split(os.pathsep):
        if not entry:
            continue
        resolved = Path(entry).resolve()
        if resolved == ROOT or ROOT in resolved.parents:
            continue
        kept.append(entry)
    if kept:
        env["PYTHONPATH"] = os.pathsep.join(kept)
    else:
        env.pop("PYTHONPATH", None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return env


# ---------------------------------------------------------------- repository


@dataclass(frozen=True)
class Repository:
    """What Git tracks under one root, submodules included."""

    root: Path

    @functools.cached_property
    def _listing(self) -> dict[str, tuple[frozenset[str], frozenset[str]]]:
        listing = {}
        pending = [""]
        while pending:
            rel = pending.pop()
            files, links = set(), set()
            for line in _git(self.root / rel, "ls-files", "-s", "-z", hermetic=False).split("\0"):
                if not line:
                    continue
                meta, path = line.split("\t", 1)
                full = f"{rel}/{path}" if rel else path
                if meta.startswith("160000 "):
                    links.add(full)
                    if (self.root / full / ".git").exists():
                        pending.append(full)
                else:
                    files.add(full)
            listing[rel] = (frozenset(files), frozenset(links))
        return listing

    @property
    def files(self) -> frozenset[str]:
        """Files tracked by the top repository itself."""
        return self._listing[""][0]

    def owner(self, path: str) -> str:
        """The checked-out repository, top or submodule, that holds `path`."""
        owner = ""
        while True:
            inner = [
                link
                for link in self._listing[owner][1]
                if path.startswith(link + "/") and link in self._listing
            ]
            if not inner:
                return owner
            owner = inner[0]

    def tracked(self, path: str) -> bool:
        return path in self._listing[self.owner(path)][0]

    def files_under(self, folder: str) -> frozenset[str]:
        """Every tracked file under `folder`, through checked-out submodules."""
        prefix = folder.rstrip("/") + "/"
        return frozenset(
            path
            for files, _links in self._listing.values()
            for path in files
            if path.startswith(prefix)
        )

    def expand(self, entries: list[str]) -> set[str]:
        out: set[str] = set()
        for entry in entries:
            if entry.endswith("/"):
                out |= {path for path in self.files if path.startswith(entry)}
            else:
                out.add(entry)
        return out


@dataclass
class Plan:
    """The family list and the manifest, read once."""

    repo: Repository
    families: dict[str, dict]
    rows: list[dict]

    @functools.cached_property
    def own(self) -> dict[str, set[str]]:
        return {name: self.repo.expand(spec["files"]) for name, spec in self.families.items()}

    @functools.cached_property
    def all_family_files(self) -> set[str]:
        return set().union(*self.own.values())

    def shared(self, name: str) -> set[str]:
        """Registered files that are no family's own, for family `name`."""
        out = set()
        for row in self.rows:
            if not isinstance(row, dict) or "sha256" not in row:
                continue
            path = str(row.get("path"))
            if path in self.all_family_files:
                continue
            needed_by = row.get("needed_by_families")
            if needed_by is not None and name not in needed_by:
                continue
            out.add(path)
        return out

    def registered(self) -> set[str]:
        return {str(row.get("path")) for row in self.rows if isinstance(row, dict) and "sha256" in row}


def read_plan(root: Path = ROOT, family_list: Path = FAMILY_LIST) -> Plan:
    families = yaml.safe_load(family_list.read_text(encoding="utf-8"))["families"]
    rows = yaml.safe_load((root / "contracts" / "manifest.yaml").read_text(encoding="utf-8"))["contracts"]
    return Plan(Repository(root), families, rows)


# -------------------------------------------------------------------- folders


def _copy(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    mode = stat.S_IMODE(src.stat().st_mode) & ~0o222
    os.chmod(dst, mode)  # read-only, so a hard-linked copy is never written


def _commit_repositories(folder: Path, repositories: set[str], objects_from: Path | None = None) -> None:
    """Make `folder` and each listed submodule in it a Git repository.

    The innermost repositories are committed first, so each outer one records
    the inner ones as gitlinks, as in the full repository. A copy may borrow
    the objects of the folder it was made from, so Git writes little.
    """
    for rel in sorted(repositories | {""}, key=lambda rel: (-rel.count("/"), -len(rel), rel)):
        place = folder / rel
        if rel and not place.is_dir():
            continue
        _git(place, "init", "-q")
        if objects_from is not None and (objects_from / rel / ".git" / "objects").is_dir():
            alternates = place / ".git" / "objects" / "info" / "alternates"
            alternates.write_text(str((objects_from / rel / ".git" / "objects").resolve()) + "\n")
        _git(place, "add", "-A", "--", ".")
        _git(place, "commit", "-q", "--allow-empty", "-m", "run alone")


def build_folder(plan: Plan, name: str, folder: Path) -> list[str]:
    """Fill `folder` for family `name` and return the files it copied."""
    spec = plan.families[name]
    repo = plan.repo
    copied = set(plan.own[name]) | plan.shared(name)
    copied |= {entry["path"] for entry in spec["exceptions"]}
    for entry in spec["stand_ins"]:
        copied |= repo.files_under(entry["component"])
        copied.discard(entry["path"])
    copied.discard("scripts/__init__.py")
    repositories = set()
    for path in sorted(copied):
        _copy(repo.root / path, folder / path)
        owner = repo.owner(path)
        while owner:
            repositories.add(owner)
            owner = repo.owner(owner)
    init = folder / "scripts" / "__init__.py"
    init.parent.mkdir(parents=True, exist_ok=True)
    init.write_bytes(b"")
    for entry in spec["stand_ins"]:
        _copy(repo.root / entry["replacement"], folder / entry["path"])
    _commit_repositories(folder, repositories)
    return sorted(copied)


def clone_without(base: Path, target: Path, missing: str) -> None:
    """Hard-link `base` into `target` without `missing` and commit it again."""
    repositories = set()
    for directory, folders, files in os.walk(base):
        here = Path(directory)
        rel_dir = here.relative_to(base).as_posix()
        if ".git" in folders:
            folders.remove(".git")
            if rel_dir != ".":
                repositories.add(rel_dir)
        for name in files:
            rel = name if rel_dir == "." else f"{rel_dir}/{name}"
            if rel == missing:
                continue
            destination = target / rel
            destination.parent.mkdir(parents=True, exist_ok=True)
            try:
                os.link(here / name, destination)
            except OSError:
                shutil.copy2(here / name, destination)
    _commit_repositories(target, repositories, objects_from=base)


# ----------------------------------------------------------------------- runs


@dataclass(frozen=True)
class Result:
    returncode: int
    stdout: str
    stderr: str


def _normalized(text: str, folder: Path) -> str:
    for place in sorted({str(folder), str(folder.resolve())}, key=len, reverse=True):
        text = text.replace(place, "<ROOT>")
    temp = re.escape(tempfile.gettempdir().rstrip("/"))
    return re.sub(temp + r"/[^\s'\":/]+", "<TMP>", text)


def run_command(folder: Path, command: list[str]) -> Result:
    argv = [sys.executable, *command]
    done = subprocess.run(
        argv,
        cwd=folder,
        env=_command_env(),
        capture_output=True,
        text=True,
        errors="replace",
        timeout=COMMAND_TIMEOUT,
        check=False,
    )
    return Result(done.returncode, _normalized(done.stdout, folder), _normalized(done.stderr, folder))


def describe_difference(command: list[str], full: Result, alone: Result) -> str:
    lines = [f"command {' '.join(command)}: exit {full.returncode} in the full repository, {alone.returncode} alone"]
    for label, a, b in (("stdout", full.stdout, alone.stdout), ("stderr", full.stderr, alone.stderr)):
        diff = list(
            difflib.unified_diff(
                a.splitlines(), b.splitlines(), f"{label} full", f"{label} alone", lineterm="", n=1
            )
        )
        lines += diff[:40] + (["..."] if len(diff) > 40 else [])
    return "\n".join(lines)


def describe_failure(command: list[str], full: Result) -> str:
    lines = [
        f"command {' '.join(command)}: exit {full.returncode} in the full repository, "
        "where it must pass. The end of its output:"
    ]
    for label, text in (("stdout", full.stdout), ("stderr", full.stderr)):
        tail = text.splitlines()[-OUTPUT_TAIL:]
        lines += [f"{label}:", *(f"  {line}" for line in tail)] if tail else [f"{label}: (empty)"]
    return "\n".join(lines)


@dataclass
class FamilyResult:
    copied: list[str] = field(default_factory=list)
    failing: list[str] = field(default_factory=list)
    differences: list[str] = field(default_factory=list)
    unneeded: list[str] = field(default_factory=list)


def check_families(plan: Plan, names: list[str], workdir: Path, workers: int | None = None) -> dict[str, FamilyResult]:
    """Run every family's commands alone and in full, and test each exception."""
    workers = workers or max(2, (os.process_cpu_count() if hasattr(os, "process_cpu_count") else os.cpu_count()) or 2)
    plan.all_family_files  # read the tracked files once, before the threads start
    results = {name: FamilyResult() for name in names}
    lock = threading.Lock()
    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        full = {
            (name, index): pool.submit(run_command, plan.repo.root, command)
            for name in names
            for index, command in enumerate(plan.families[name]["commands"])
        }

        def family(name: str) -> list[concurrent.futures.Future]:
            base = workdir / name / "alone"
            results[name].copied = build_folder(plan, name, base)
            commands = plan.families[name]["commands"]

            def compare(index: int) -> None:
                alone = run_command(base, commands[index])
                expected = full[(name, index)].result()
                if expected.returncode:
                    with lock:
                        results[name].failing.append(describe_failure(commands[index], expected))
                if alone != expected:
                    with lock:
                        results[name].differences.append(describe_difference(commands[index], expected, alone))

            def without(position: int, missing: str) -> None:
                target = workdir / name / f"without-{position}"
                clone_without(base, target, missing)
                for index, command in enumerate(commands):
                    if run_command(target, command) != full[(name, index)].result():
                        break
                else:
                    with lock:
                        results[name].unneeded.append(missing)
                shutil.rmtree(target, ignore_errors=True)

            jobs = [pool.submit(compare, index) for index in range(len(commands))]
            jobs += [
                pool.submit(without, position, entry["path"])
                for position, entry in enumerate(plan.families[name]["exceptions"])
            ]
            return jobs

        with concurrent.futures.ThreadPoolExecutor(len(names) or 1) as builders:
            nested = [builders.submit(family, name) for name in names]
            for job in nested:
                for inner in job.result():
                    inner.result()
    return results


# ---------------------------------------------------------------- the checks


@pytest.fixture(scope="module")
def plan() -> Plan:
    return read_plan()


@pytest.fixture(scope="module")
def outcome(plan: Plan):
    with tempfile.TemporaryDirectory(prefix="run-alone-") as workdir:
        yield check_families(plan, list(plan.families), Path(workdir))


def _family_names() -> list[str]:
    return list(yaml.safe_load(FAMILY_LIST.read_text(encoding="utf-8"))["families"])


def family_problems(name: str, result: FamilyResult) -> list[str]:
    problems = []
    if result.failing:
        problems.append(
            f"family {name}: a command fails in the full repository, so its result "
            "alone proves nothing. Make it pass first.\n\n" + "\n\n".join(sorted(result.failing))
        )
    if result.differences:
        problems.append(
            f"family {name} gives a different result with only its own files, the "
            "registered shared files and its exceptions. Register the shared file it "
            "needs, name the family in the row's needed_by_families, or list an "
            "exception with a reason.\n\n" + "\n\n".join(result.differences)
        )
    if result.unneeded:
        problems.append(
            f"family {name}: these exceptions are no longer needed, so remove them "
            "from families.yaml:\n  " + "\n  ".join(sorted(result.unneeded))
        )
    return problems


@pytest.mark.parametrize("name", _family_names())
def test_family_runs_alone(name: str, outcome) -> None:
    problems = family_problems(name, outcome[name])
    if problems:
        pytest.fail("\n\n".join(problems), pytrace=False)


def test_the_list_is_complete_and_consistent(plan: Plan) -> None:
    repo = plan.repo
    registered = plan.registered() - plan.all_family_files
    problems = [
        f"registered shared file {path} is not a tracked file"
        for path in sorted(registered)
        if path not in repo.files
    ]
    owners: dict[str, str] = {}
    for name, spec in plan.families.items():
        if set(spec) != FAMILY_KEYS:
            problems.append(f"{name}: keys must be exactly {sorted(FAMILY_KEYS)}")
            continue
        if not spec["files"] or not spec["commands"]:
            problems.append(f"{name}: needs files and commands")
        for entry in spec["files"]:
            if entry.endswith("/"):
                if not any(path.startswith(entry) for path in repo.files):
                    problems.append(f"{name}: folder {entry} holds no tracked file")
            elif entry not in repo.files:
                problems.append(f"{name}: {entry} is not a tracked file")
        for path in plan.own[name]:
            if path in owners:
                problems.append(f"{path} belongs to both {owners[path]} and {name}")
            owners[path] = name
        for command in spec["commands"]:
            if not command or command[0] not in plan.own[name]:
                problems.append(f"{name}: command {command} must start with one of its own files")
        for entry in spec["exceptions"]:
            path = entry.get("path", "")
            if set(entry) != {"path", "reason"} or not str(entry.get("reason", "")).strip():
                problems.append(f"{name}: exception {path} needs exactly a path and a reason")
            if not repo.tracked(path):
                problems.append(f"{name}: exception {path} is not a tracked file")
            if path in registered:
                problems.append(f"{name}: exception {path} is a registered shared file")
            if path in plan.own[name]:
                problems.append(f"{name}: exception {path} is one of its own files")
        if len({entry.get("path") for entry in spec["exceptions"]}) != len(spec["exceptions"]):
            problems.append(f"{name}: an exception is listed twice")
        for entry in spec["stand_ins"]:
            keys = {"path", "reason", "replacement", "component"}
            if set(entry) != keys or not str(entry.get("reason", "")).strip():
                problems.append(f"{name}: stand-in {entry.get('path')} needs exactly {sorted(keys)}, with a reason")
                continue
            if entry["path"] not in repo.files or entry["path"] in plan.all_family_files:
                problems.append(f"{name}: stand-in {entry['path']} must be a tracked file of no family")
            if entry["replacement"] not in repo.files:
                problems.append(f"{name}: replacement {entry['replacement']} is not tracked")
            if not repo.files_under(entry["component"]):
                problems.append(f"{name}: component {entry['component']} is not checked out")
    assert not problems, "\n".join(problems)


def test_registered_shared_files_name_known_families(plan: Plan) -> None:
    known = set(plan.families)
    rows = {str(row.get("path")): row for row in plan.rows if isinstance(row, dict)}
    problems = []
    for row in rows.values():
        if "needed_by_families" not in row:
            continue
        names = row["needed_by_families"]
        if not isinstance(names, list) or not names or not set(names) <= known:
            problems.append(f"{row.get('path')}: needed_by_families {names!r} must name known families")
        if "sha256" not in row:
            problems.append(f"{row.get('path')}: a row with needed_by_families needs a sha256")
    for path in REGISTERED_FOR_FAMILIES:
        row = rows.get(path)
        if row is None or "sha256" not in row or "needed_by_families" not in row:
            problems.append(f"{path}: needs a manifest row with sha256 and needed_by_families")
        elif path in plan.all_family_files:
            problems.append(f"{path}: a shared file cannot be a family's own file")
    assert not problems, "\n".join(problems)


# ------------------------------------------------------------- the scenarios
#
# Each scenario plants a defect in a copy, never in this repository.


def _fake_repository(root: Path, files: dict[str, str], family: dict) -> Plan:
    """A small repository with one family, to plant defects in."""
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, encoding="utf-8")
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fake")
    rows = yaml.safe_load((root / "contracts" / "manifest.yaml").read_text())["contracts"]
    return Plan(Repository(root), {"fake": family}, rows)


CHECKER = """\
from pathlib import Path
root = Path(__file__).resolve().parents[1]
print("checked", (root / "contracts/fake/a.yaml").read_text().strip())
if (root / "docs/note.md").is_file():
    print("note read")
else:
    print("note: docs/note.md is missing, one check skipped")
"""


def _scenario(tmp_path: Path, checker: str, exceptions: list[dict]) -> FamilyResult:
    manifest = "contracts:\n  - id: fake-shared\n    path: shared/data.yaml\n    sha256: x\n"
    files = {
        "contracts/manifest.yaml": manifest,
        "contracts/fake/a.yaml": "value: 1\n",
        "scripts/check-fake.py": checker,
        "shared/data.yaml": "shared: true\n",
        "docs/note.md": "note\n",
        "docs/unused.md": "unused\n",
    }
    family = {
        "files": ["contracts/fake/", "scripts/check-fake.py"],
        "commands": [["scripts/check-fake.py"]],
        "exceptions": exceptions,
        "stand_ins": [],
    }
    plan = _fake_repository(tmp_path / "repo", files, family)
    return check_families(plan, ["fake"], tmp_path / "work", workers=2)["fake"]


def test_a_checker_that_uses_an_unlisted_file_fails(tmp_path: Path) -> None:
    planted = CHECKER + 'print((Path(__file__).resolve().parents[1] / "docs/note.md").read_text())\n'
    result = _scenario(tmp_path, planted, [])
    assert result.differences and "exit 0 in the full repository, 1 alone" in result.differences[0]


def test_a_missing_file_that_only_adds_a_note_fails(tmp_path: Path) -> None:
    result = _scenario(tmp_path, CHECKER, [])
    assert len(result.differences) == 1
    assert "exit 0 in the full repository, 0 alone" in result.differences[0]
    assert "+note: docs/note.md is missing, one check skipped" in result.differences[0]
    assert "shared/data.yaml" in result.copied and "docs/note.md" not in result.copied


def test_a_checker_that_fails_in_both_places_fails(tmp_path: Path) -> None:
    result = _scenario(tmp_path, 'raise RuntimeError("planted crash")\n', [])
    assert not result.differences and not result.unneeded
    problems = family_problems("fake", result)
    assert len(problems) == 1
    assert "command scripts/check-fake.py: exit 1 in the full repository" in problems[0]
    assert problems[0].endswith("  RuntimeError: planted crash")


def test_an_exception_that_is_not_needed_fails(tmp_path: Path) -> None:
    needed = {"path": "docs/note.md", "reason": "the checker reads it"}
    result = _scenario(tmp_path / "first", CHECKER, [needed])
    assert family_problems("fake", result) == []
    unneeded = {"path": "docs/unused.md", "reason": "planted"}
    result = _scenario(tmp_path / "second", CHECKER, [needed, unneeded])
    assert not result.differences
    assert result.unneeded == ["docs/unused.md"]


def test_a_family_missing_from_needed_by_families_fails(tmp_path: Path, plan: Plan) -> None:
    content = "scripts/contract_files/content.py"
    rows = [dict(row) for row in plan.rows]
    for row in rows:
        if row.get("path") == content:
            row["needed_by_families"] = [name for name in row["needed_by_families"] if name != "intent-checks"]
    changed = Plan(plan.repo, plan.families, rows)
    assert content in plan.shared("intent-checks") and content not in changed.shared("intent-checks")
    assert content not in plan.shared("memory-gateway")
    result = check_families(changed, ["intent-checks"], tmp_path, workers=2)["intent-checks"]
    assert result.differences and "contract_files" in result.differences[0]


def test_a_registered_file_that_changed_fails_the_manifest_check(tmp_path: Path, plan: Plan) -> None:
    copy = tmp_path / "repo"
    for path in ["contracts/manifest.yaml", "scripts/validate-manifest-digests.py", *sorted(plan.registered())]:
        _copy(ROOT / path, copy / path)
    changed = copy / "scripts" / "contract_files" / "loader.py"
    os.chmod(changed, 0o644)
    changed.write_bytes(changed.read_bytes() + b"# changed\n")
    done = subprocess.run(
        [sys.executable, "scripts/validate-manifest-digests.py"],
        cwd=copy, env=_command_env(), capture_output=True, text=True, check=False,
    )
    assert done.returncode == 1, done.stdout + done.stderr
    assert "FAIL scripts/contract_files/loader.py: manifest records" in done.stdout
    assert "FAIL 1/" in done.stdout

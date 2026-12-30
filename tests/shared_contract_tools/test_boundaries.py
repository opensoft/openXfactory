"""The shared contract tools stand apart from the contract families.

Three checks from `separate-shared-contract-tools` (FR-003, FR-004):

* no tracked Python file, shell script or workflow uses an old name of the
  four moved modules, other than the test of the old names;
* neither new folder, nor the release command, imports, loads or runs family
  code, and the reader imports nothing from this repository outside its own
  folder;
* the reader works when it is copied alone.

The old names are built from parts below, so this file does not use them and
needs no exception of its own.
"""

from __future__ import annotations

import ast
import functools
import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path, PurePosixPath

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]

OLD_PACKAGE = "hermes_runtime" + "_validation"
OLD_MODULES = ("loader", "content", "release", "domain_regression")
OLD_NAMES_TEST = "tests/shared_contract_tools/test_old_names.py"
# Workflows are searched as text only.
OLD_NAME_FILES = ("*.py", "*.sh", ".github/workflows/*.yml", ".github/workflows/*.yaml")

READER = "scripts/contract_files"
RELEASE_TOOLS = "scripts/contract_release"
RELEASE_COMMAND = "scripts/validate-contract-release.py"
# The files of each contract family: exact paths, or folders ending in `/`.
FAMILY_LIST = ROOT / "tests/shared_contract_tools/families.yaml"

# Script and test packages of the seven contract families. The validators of
# the learning records, omnigent and memory gateway families are standalone
# scripts with dashes in their names, so they have no import name.
FAMILY_MODULES = (
    "scripts.hermes_runtime_validation",
    "scripts.intent_compliance",
    "scripts.council_convening",
    "xfactory.avatar_runtime",
    "xfactory.memory_gateway",
    "tests.hermes_runtime_contracts",
    "tests.council_convening",
    "tests.avatar_runtime",
    "tests.avatar_client_validator",
)
# `scripts/`, `tests/` and `xfactory/` are each put on `sys.path` somewhere,
# so a family package can also be imported by its bare name.
FAMILY_NAMES = FAMILY_MODULES + tuple(name.split(".", 1)[1] for name in FAMILY_MODULES)

_OLD_TEXT = re.compile(rf"{OLD_PACKAGE}[./](?:{'|'.join(OLD_MODULES)})\b")
_LINE_LEAD = re.compile(r"^\s*(?:#:?|\*)?\s*")
_HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1")
_IMPORT_CALLS = {"import_module", "__import__"}
_LOADER_CALLS = {"spec_from_file_location", "SourceFileLoader", "run_path", "run_module"}
_SUBPROCESS_CALLS = {"run", "Popen", "check_output", "check_call", "call"}
_JOIN_CALLS = {"join", "joinpath", "Path", "PurePath", "PurePosixPath"}


# --- what a file names and imports ------------------------------------------


def _old_module(name: str) -> str | None:
    """The old module that a dotted name is, or sits inside, if any."""
    parts = name.split(".")
    for index in range(len(parts) - 1):
        if parts[index] == OLD_PACKAGE and parts[index + 1] in OLD_MODULES:
            return ".".join(parts[: index + 2])
    return None


def _absolute(module: str | None, level: int, package: list[str]) -> str | None:
    if not level:
        return module or ""
    if level - 1 > len(package):
        return None
    base = package[: len(package) - level + 1]
    return ".".join([*base, *([module] if module else [])])


def _constant_strings(node: ast.AST) -> list[str]:
    return [
        item.value
        for item in ast.walk(node)
        if isinstance(item, ast.Constant) and isinstance(item.value, str)
    ]


def _call_name(node: ast.Call) -> str:
    function = node.func
    if isinstance(function, ast.Attribute):
        return function.attr
    return function.id if isinstance(function, ast.Name) else ""


def _import_call_targets(node: ast.Call) -> list[str]:
    """Modules that an `importlib.import_module` or `__import__` call loads."""
    if not node.args or not isinstance(node.args[0], ast.Constant):
        return []
    name = node.args[0].value
    if not isinstance(name, str):
        return []
    if name.startswith(".") and _call_name(node) == "import_module":
        anchor = node.args[1] if len(node.args) > 1 else None
        for keyword in node.keywords:
            if keyword.arg == "package":
                anchor = keyword.value
        if not (isinstance(anchor, ast.Constant) and isinstance(anchor.value, str)):
            return []
        level = len(name) - len(name.lstrip("."))
        name = _absolute(name.lstrip(".") or None, level, anchor.value.split("."))
        if name is None:
            return []
    targets = [name]
    for keyword in node.keywords:
        if keyword.arg == "fromlist":
            targets += [f"{name}.{item}" for item in _constant_strings(keyword.value)]
    return targets


def imported_names(tree: ast.AST, relative: str):
    """(line, module) for every import in the tree, lazy ones included.

    `from a import b` yields both `a` and `a.b`, because `b` may be a module.
    Relative imports are resolved against the file's own folder.
    """
    package = list(PurePosixPath(relative).parent.parts)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node.lineno, alias.name
        elif isinstance(node, ast.ImportFrom):
            base = _absolute(node.module, node.level, package)
            if base is None:
                continue
            yield node.lineno, base
            for alias in node.names:
                if alias.name != "*":
                    yield node.lineno, f"{base}.{alias.name}" if base else alias.name
        elif isinstance(node, ast.Call) and _call_name(node) in _IMPORT_CALLS:
            for target in _import_call_targets(node):
                yield node.lineno, target


def _shell_chunks(text: str):
    """(offset, text) of each quoted string and here-document in a script."""
    index, size = 0, len(text)
    while index < size:
        character = text[index]
        if character == "\\":
            index += 2
        elif character == "#" and (index == 0 or text[index - 1] in " \t\n;"):
            end = text.find("\n", index)
            index = size if end < 0 else end
        elif character == "'":
            end = text.find("'", index + 1)
            end = size if end < 0 else end
            yield index + 1, text[index + 1 : end]
            index = end + 1
        elif character == '"':
            end = index + 1
            while end < size and text[end] != '"':
                end += 2 if text[end] == "\\" else 1
            yield index + 1, text[index + 1 : end]
            index = end + 1
        elif text.startswith("<<", index) and (match := _HEREDOC.match(text, index)):
            start = text.find("\n", match.end())
            if start < 0:
                return
            closing = re.compile(rf"^\t*{match.group(2)}[ \t]*$", re.M).search(text, start + 1)
            end = closing.start() if closing else size
            yield start + 1, text[start + 1 : end]
            index = closing.end() if closing else size
        else:
            index += 1


def _python_trees(relative: str, text: str):
    """(line offset, tree) for the Python in a file or in a shell script."""
    if relative.endswith(".py"):
        try:
            yield 0, ast.parse(text, filename=relative)
        except SyntaxError:
            pass  # Python cannot import from it either; the text search still runs.
        return
    for offset, chunk in _shell_chunks(text):
        try:
            tree = ast.parse(textwrap.dedent(chunk))
        except SyntaxError:
            continue
        yield text.count("\n", 0, offset), tree


def old_name_uses(relative: str, text: str) -> list[tuple[int, str]]:
    """(line, what) for every use of an old name in one file's text."""
    uses: set[tuple[int, str]] = set()
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        match = _OLD_TEXT.search(line)
        if match:
            uses.add((number, f"names {match.group(0)}"))
            continue
        if number < len(lines):
            # A name in prose may wrap onto the next line, even mid-word.
            tail = line.rstrip()
            joined = tail + _LINE_LEAD.sub("", lines[number], count=1)
            for match in _OLD_TEXT.finditer(joined):
                if match.start() < len(tail) < match.end():
                    uses.add((number, f"names {match.group(0)} across a line break"))
    # Parsing every file is slow. An import the resolver can see either spells
    # the package name or is a relative import inside the package itself.
    parsed = relative.endswith((".py", ".sh"))
    if parsed and (OLD_PACKAGE in text or relative.startswith(f"scripts/{OLD_PACKAGE}/")):
        for offset, tree in _python_trees(relative, text):
            for line, module in imported_names(tree, relative):
                old = _old_module(module)
                if old:
                    uses.add((line + offset, f"imports {old}"))
    return sorted(uses)


def _tracked(*patterns: str, root: Path = ROOT) -> list[str]:
    listed = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--", *patterns],
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8")
    return sorted(path for path in listed.split("\0") if path)


# --- old names ---------------------------------------------------------------


def old_name_findings(root: Path = ROOT) -> list[str]:
    """`file:line: what` for every use of an old name in the tracked code."""
    found = []
    for relative in _tracked(*OLD_NAME_FILES, root=root):
        path = root / relative
        if relative == OLD_NAMES_TEST or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        found += [f"{relative}:{line}: {what}" for line, what in old_name_uses(relative, text)]
    return found


def test_no_tracked_code_uses_an_old_name() -> None:
    found = old_name_findings()
    assert not found, (
        "use the new names in scripts.contract_files and scripts.contract_release:\n"
        + "\n".join(found)
    )


_OLD = f"scripts.{OLD_PACKAGE}"
_OLD_PATH = f"scripts/{OLD_PACKAGE}"
_HEAD, _REST = OLD_PACKAGE[:-10], OLD_PACKAGE[-10:]
PLANTED = {
    "dotted name in a string": ("tests/x.py", f'name = "{_OLD}.loader"\n'),
    "file path in a comment": ("scripts/x.py", f"# see {_OLD_PATH}/content.py:10\n"),
    "file path wrapped at a slash": (
        "scripts/x.py",
        f"#: see `{_OLD_PATH}/\n#: release.py` here\n",
    ),
    "file path wrapped mid-word": (
        "scripts/x.py",
        f'"""see `scripts/{_HEAD}\n    {_REST}/domain_regression.py`"""\n',
    ),
    "module from its package": ("scripts/x.py", f"from {_OLD} import release\n"),
    "several modules in parentheses": (
        "scripts/x.py",
        f"from {_OLD} import (\n    fixtures,\n    domain_regression,\n)\n",
    ),
    "relative from a sibling": (
        f"{_OLD_PATH}/catalog.py",
        "from .loader import load_yaml_document\n",
    ),
    "relative package import": (f"{_OLD_PATH}/consumer_handoff.py", "from . import content\n"),
    "relative from a sub-package": (
        f"{_OLD_PATH}/semantics/x.py",
        "from ..loader import YamlLoadError\n",
    ),
    "relative from another package": (
        "scripts/council_convening/records.py",
        f"from ..{OLD_PACKAGE}.loader import load_yaml_bytes\n",
    ),
    "lazy import in a function": (
        "tests/x.py",
        f"def probe():\n    from {_OLD} import content\n    return content\n",
    ),
    "relative import_module": (
        "tests/x.py",
        f'import importlib\nimportlib.import_module(".release", "{_OLD}")\n',
    ),
    "__import__ with a fromlist": ("tests/x.py", f'__import__("{_OLD}", fromlist=["loader"])\n'),
    "bare package name": ("scripts/x.py", f"import {OLD_PACKAGE}.content\n"),
    "shell -c program": (
        "scripts/x.sh",
        f"#!/bin/sh\n# don't miss it\npython3 -c 'import sys\nfrom {_OLD} import loader\n"
        "print(loader)' \"$1\"\n",
    ),
    "shell here-document": (
        "scripts/x.sh",
        f"#!/bin/sh\npython3 - <<'PY'\nfrom {_OLD} import (\n    release,\n)\nPY\n",
    ),
    "workflow step": (
        ".github/workflows/x.yml",
        f"    steps:\n      - run: python3 -m {_OLD}.release --help\n",
    ),
}
NOT_PLANTED = {
    "another module of the package": ("scripts/x.py", f"from {_OLD} import fixtures, catalog\n"),
    "a sibling that stays": (
        f"{_OLD_PATH}/fixtures.py",
        "from .catalog import ContractCatalog\nfrom . import migration\n",
    ),
    "the new names": (
        "scripts/x.py",
        "from scripts.contract_files import loader\n"
        "from scripts.contract_release.release import build_release_inventory\n",
    ),
    "the package in prose": (
        "scripts/x.py",
        f"# `{_OLD_PATH}/` holds the Hermes checks\n# release notes follow\n",
    ),
    "a longer module name": (
        "scripts/x.py",
        f"# {_OLD}.release_notes and {_OLD_PATH}/contents.yaml\n",
    ),
}


@pytest.mark.parametrize("form", sorted(PLANTED))
def test_a_planted_use_of_an_old_name_is_found(form: str) -> None:
    relative, text = PLANTED[form]
    assert old_name_uses(relative, text), f"the search misses {form}"


@pytest.mark.parametrize("form", sorted(NOT_PLANTED))
def test_a_name_that_is_not_old_is_not_found(form: str) -> None:
    relative, text = NOT_PLANTED[form]
    assert old_name_uses(relative, text) == []


def test_an_old_name_in_a_workflow_is_found(tmp_path: Path) -> None:
    workflows = tmp_path / ".github/workflows"
    workflows.mkdir(parents=True)
    (workflows / "check.yml").write_text(f"steps:\n  - run: python3 -m {_OLD}.release\n")
    (workflows / "other.yaml").write_text(f"# reads {_OLD_PATH}/loader.py\n")
    (tmp_path / "notes.txt").write_text(f"{_OLD}.content\n")
    _git(tmp_path, "init", "--quiet")
    _git(tmp_path, "add", ".")
    assert old_name_findings(tmp_path) == [
        f".github/workflows/check.yml:2: names {OLD_PACKAGE}.release",
        f".github/workflows/other.yaml:1: names {OLD_PACKAGE}/loader",
    ]


def test_the_search_names_the_line() -> None:
    relative, text = PLANTED["shell -c program"]
    assert old_name_uses(relative, text) == [(4, f"imports {_OLD}.loader")]
    relative, text = PLANTED["file path wrapped at a slash"]
    assert old_name_uses(relative, text) == [
        (1, f"names {OLD_PACKAGE}/release across a line break")
    ]


# --- import boundary ---------------------------------------------------------


def _repository_names() -> set[str]:
    """Top-level names that resolve to this repository's own code."""
    names = set()
    for folder in (ROOT, ROOT / "scripts", ROOT / "tests"):
        for entry in folder.iterdir():
            if entry.suffix == ".py":
                names.add(entry.stem)
            elif entry.is_dir() and (entry / "__init__.py").is_file():
                names.add(entry.name)
    return names - set(sys.stdlib_module_names)


def _is_family(module: str) -> bool:
    return any(module == name or module.startswith(name + ".") for name in FAMILY_NAMES)


@functools.lru_cache(maxsize=None)
def _family_index() -> tuple[dict[str, str], tuple[tuple[str, str], ...]]:
    """Exact family files and family folders, each with its family."""
    families = yaml.safe_load(FAMILY_LIST.read_text(encoding="utf-8"))["families"]
    files, folders = {}, []
    for name, spec in families.items():
        for entry in spec["files"]:
            if entry.endswith("/"):
                folders.append((entry, name))
            else:
                files[entry] = name
    return files, tuple(folders)


def family_of(relative: str) -> str | None:
    """The family that a repository path belongs to, if any."""
    files, folders = _family_index()
    if relative in files:
        return files[relative]
    return next((name for folder, name in folders if relative.startswith(folder)), None)


def is_family_file(relative: str) -> bool:
    return family_of(relative) is not None


@functools.lru_cache(maxsize=None)
def _family_path_pattern() -> re.Pattern[str]:
    """A family file or folder inside a longer string."""
    files, folders = _family_index()
    paths = sorted({*files, *(folder.rstrip("/") for folder, _ in folders)}, key=len, reverse=True)
    return re.compile(rf"(?<![\w.-])(?:{'|'.join(map(re.escape, paths))})(?![\w.-])")


@functools.lru_cache(maxsize=None)
def _family_file_names() -> frozenset[str]:
    """File names that only one family's files carry."""
    owners: dict[str, set[str | None]] = {}
    for relative in _tracked():
        owners.setdefault(PurePosixPath(relative).name, set()).add(family_of(relative))
    return frozenset(
        name for name, found in owners.items() if len(found) == 1 and None not in found
    )


def _names_family_code(value: str) -> bool:
    if _is_family(value) or _family_path_pattern().search(value):
        return True
    return any(part in _family_file_names() for part in re.split(r"[\s/\\:=]+", value))


def _module_values(tree: ast.AST) -> dict[str, list[ast.AST]]:
    """The values of the names bound at the top of a module."""
    values: dict[str, list[ast.AST]] = {}
    for node in getattr(tree, "body", []):
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets, value = [node.target], node.value
        else:
            continue
        for target in targets:
            if isinstance(target, ast.Name):
                values.setdefault(target.id, []).append(value)
    return values


def _path_parts(node: ast.AST) -> list[ast.AST]:
    """The parts of a path joined with `/`, `os.path.join`, `Path(...)` or `.joinpath(...)`."""
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        return _path_parts(node.left) + _path_parts(node.right)
    if isinstance(node, ast.Call) and _call_name(node) in _JOIN_CALLS:
        parts = []
        if _call_name(node) == "joinpath" and isinstance(node.func, ast.Attribute):
            parts = _path_parts(node.func.value)
        for argument in node.args:
            parts += _path_parts(argument)
        return parts
    return [node]


def _path_texts(
    node: ast.AST, names: dict[str, list[ast.AST]], seen: frozenset[str] = frozenset()
):
    """The strings that an argument may name a file or module with.

    Joined parts are put back together, and a name bound at the top of the
    module stands for its value.
    """
    parts = _path_parts(node)
    if len(parts) == 1 and parts[0] is node:
        if isinstance(node, ast.Constant):
            if isinstance(node.value, str):
                yield node.value
        elif isinstance(node, ast.Name):
            if node.id not in seen:
                for value in names.get(node.id, []):
                    yield from _path_texts(value, names, seen | {node.id})
        else:
            for child in ast.iter_child_nodes(node):
                yield from _path_texts(child, names, seen)
        return
    joined: list[str] = []
    for part in parts:
        if isinstance(part, ast.Constant) and isinstance(part.value, str):
            joined.append(part.value)
            continue
        if joined:
            yield "/".join(joined)
            joined = []
        yield from _path_texts(part, names, seen)
    if joined:
        yield "/".join(joined)


def _runs_git(node: ast.Call) -> bool:
    """Git only reads the files it is given, as data."""
    program = node.args[0] if node.args else None
    if not isinstance(program, (ast.List, ast.Tuple)) or not program.elts:
        return False
    first = program.elts[0]
    return isinstance(first, ast.Constant) and first.value == "git"


def _shared_tool_files() -> list[str]:
    files = [RELEASE_COMMAND]
    for folder in (READER, RELEASE_TOOLS):
        files += sorted(path.relative_to(ROOT).as_posix() for path in (ROOT / folder).rglob("*.py"))
    return files


def family_imports(relative: str, text: str) -> list[str]:
    """Each import, load or run of family code, as `file:line: what`.

    Family modules are found by name. Family files, from `families.yaml`, are
    found by path in the arguments of loader and subprocess calls: in strings,
    in paths joined with `/`, `os.path.join` or `Path(...)`, in names bound at
    the top of the module, and by a file name that only one family's files
    carry. A path that is only data, such as a release member or an argument
    of Git, is no load. Names computed at run time, such as with f-strings or
    `exec`, are out of scope here: the runtime check covers what is really
    loaded.
    """
    tree = ast.parse(text, filename=relative)
    found = {
        (line, f"imports {module}")
        for line, module in imported_names(tree, relative)
        if _is_family(module)
    }
    names = _module_values(tree)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        if _call_name(node) in _LOADER_CALLS:
            verb = "loads"
        elif _call_name(node) in _SUBPROCESS_CALLS and not _runs_git(node):
            verb = "runs"
        else:
            continue
        for argument in [*node.args, *(keyword.value for keyword in node.keywords)]:
            for value in _path_texts(argument, names):
                if _names_family_code(value):
                    found.add((node.lineno, f"{verb} {value}"))
    return [f"{relative}:{line}: {what}" for line, what in sorted(found)]


def outside_reader_imports(relative: str, text: str, names: set[str]) -> list[str]:
    """Each import of this repository's code from outside the reader's folder."""
    found = set()
    for line, module in imported_names(ast.parse(text, filename=relative), relative):
        inside = module == "scripts.contract_files" or module.startswith("scripts.contract_files.")
        if module.split(".")[0] in names and not inside:
            found.add(f"{relative}:{line}: imports {module}")
    return sorted(found)


def test_the_shared_tools_import_no_family_code() -> None:
    files = _shared_tool_files()
    assert {f"{READER}/loader.py", f"{READER}/content.py"} <= set(files)
    assert {f"{RELEASE_TOOLS}/release.py", f"{RELEASE_TOOLS}/domain_regression.py"} <= set(files)
    found = []
    for relative in files:
        found += family_imports(relative, (ROOT / relative).read_text(encoding="utf-8"))
    assert not found, "the shared tools must not import family code:\n" + "\n".join(found)


def test_the_family_files_come_from_the_family_list() -> None:
    assert family_of("scripts/validate-omnigent-contracts.py") == "omnigent"
    assert family_of("scripts/hermes_runtime_validation/catalog.py") == "hermes"
    assert family_of("tests/intent-compliance/test_x.py") == "intent-checks"
    assert not is_family_file(f"{RELEASE_TOOLS}/release.py")
    assert not is_family_file("tests/hermes_runtime_contracts/test_domain_regression.py")
    assert {"validate-pattern-ledger.py", "support.py"} <= _family_file_names()
    assert not {"__init__.py", "conftest.py", "release.py"} & _family_file_names()


def test_the_reader_imports_nothing_else_from_this_repository() -> None:
    names = _repository_names()
    assert {"scripts", "xfactory", "carved_reach"} <= names
    assert "yaml" not in names
    found = []
    for path in sorted((ROOT / READER).rglob("*.py")):
        relative = path.relative_to(ROOT).as_posix()
        found += outside_reader_imports(relative, path.read_text(encoding="utf-8"), names)
    assert not found, "the reader must stand alone:\n" + "\n".join(found)


def test_a_planted_family_import_is_found() -> None:
    planted = (
        "VALIDATOR = ROOT / 'scripts' / 'validate-crystallizer-contracts.py'\n"
        "MEMBERS = ['scripts/validate-intent-compliance.py', 'contracts/omnigent/']\n"
        "def check():\n"
        f"    from {_OLD} import catalog\n"
        "    import intent_compliance.authority_repository\n"
        "    from ..council_convening import records\n"
        "    importlib.import_module('xfactory.memory_gateway')\n"
        "    spec_from_file_location('x', ROOT / 'tests/hermes_runtime_contracts/support.py')\n"
        "    runpy.run_module('tests.avatar_runtime.helpers')\n"
        "    subprocess.run([sys.executable, 'scripts/validate-omnigent-contracts.py'])\n"
        "    subprocess.Popen([sys.executable, ROOT / 'scripts' / 'validate-pattern-ledger.py'])\n"
        "    subprocess.check_output([sys.executable, HERE / 'validate-derived-models.py'])\n"
        "    subprocess.check_call([sys.executable, '-m', 'pytest', 'tests/avatar_runtime'])\n"
        "    subprocess.call('python3 scripts/validate-avatar-client.py --json', shell=True)\n"
        "    subprocess.run([sys.executable, '-m', 'scripts.intent_compliance'])\n"
        "    subprocess.run([sys.executable, VALIDATOR])\n"
        "    runpy.run_path(os.path.join(ROOT, 'scripts', 'validate-memory-gateway.py'))\n"
        "    SourceFileLoader('x', str(Path('scripts', 'test-omnigent-semantic-wiring.py')))\n"
        "    spec_from_file_location('x', ROOT.joinpath('xfactory', 'avatar_runtime', 'x.py'))\n"
        "    subprocess.run(['git', 'show', 'HEAD:scripts/validate-intent-compliance.py'])\n"
        "    return sorted(MEMBERS)\n"
    )
    found = family_imports(f"{RELEASE_TOOLS}/release.py", planted)
    assert [entry.split(": ", 1)[1] for entry in found] == [
        f"imports {_OLD}",
        f"imports {_OLD}.catalog",
        "imports intent_compliance.authority_repository",
        "imports scripts.council_convening",
        "imports scripts.council_convening.records",
        "imports xfactory.memory_gateway",
        "loads tests/hermes_runtime_contracts/support.py",
        "loads tests.avatar_runtime.helpers",
        "runs scripts/validate-omnigent-contracts.py",
        "runs scripts/validate-pattern-ledger.py",
        "runs validate-derived-models.py",
        "runs tests/avatar_runtime",
        "runs python3 scripts/validate-avatar-client.py --json",
        "runs scripts.intent_compliance",
        "runs scripts/validate-crystallizer-contracts.py",
        "loads scripts/validate-memory-gateway.py",
        "loads scripts/test-omnigent-semantic-wiring.py",
        "loads xfactory/avatar_runtime/x.py",
    ]
    reader = (
        "import yaml\n"
        "from . import content\n"
        "from .. import carved_reach\n"
        "import carved_reach\n"
    )
    assert outside_reader_imports(f"{READER}/loader.py", reader, _repository_names()) == [
        f"{READER}/loader.py:3: imports scripts",
        f"{READER}/loader.py:3: imports scripts.carved_reach",
        f"{READER}/loader.py:4: imports carved_reach",
    ]


# Put at the top of a probe. It records the file of every module that runs,
# also one loaded by path that never enters `sys.modules`.
FILE_RECORDER = textwrap.dedent(
    """
    import sys

    _ran = set()

    def _record(event, arguments):
        if event == "exec" and hasattr(arguments[0], "co_filename"):
            _ran.add(arguments[0].co_filename)

    sys.addaudithook(_record)

    def ran_files():
        files = {getattr(module, "__file__", None) for module in list(sys.modules.values())}
        return sorted(name for name in files | _ran if isinstance(name, str))
    """
)


def repository_files(locations: list[str]) -> list[str]:
    """The files among `locations` that are in this repository, relative to it."""
    found = set()
    for location in locations:
        if location.startswith("<"):
            continue  # frozen modules and code from strings
        path = Path(location).resolve()
        if path.is_relative_to(ROOT):
            found.add(path.relative_to(ROOT).as_posix())
    return sorted(found)


_RUNTIME_PROBE = FILE_RECORDER + textwrap.dedent(
    """
    import importlib, importlib.util, json
    from pathlib import Path

    root = Path(sys.argv[1])
    # As the release command runs: its own folder first, then the root.
    sys.path[:0] = [str(root / "scripts"), str(root)]

    def load(name, relative):
        spec = importlib.util.spec_from_file_location(name, root / relative)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    for name in sys.argv[2:]:
        if "/" in name:
            load("planted", name)  # under another name, outside `sys.modules`
        else:
            importlib.import_module(name)
    command = load("release_command", "scripts/validate-contract-release.py")
    # Building the list also runs the release tool's lazy imports.
    command.release.release_membership(root)
    print(json.dumps({"modules": sorted(sys.modules), "files": ran_files()}))
    """
)
SHARED_TOOL_MODULES = (
    "scripts.contract_files.loader",
    "scripts.contract_files.content",
    "scripts.contract_release.release",
    "scripts.contract_release.domain_regression",
)


def _probe(*loads: str) -> tuple[set[str], list[str]]:
    """The modules that the probe loads, and their files in this repository."""
    completed = subprocess.run(
        [sys.executable, "-c", _RUNTIME_PROBE, str(ROOT), *loads],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    report = json.loads(completed.stdout)
    return set(report["modules"]), repository_files(report["files"])


def loaded_family_code(modules: set[str], files: list[str]) -> list[str]:
    return sorted(name for name in modules if _is_family(name)) + [
        path for path in files if is_family_file(path)
    ]


def test_loading_the_shared_tools_loads_no_family_code() -> None:
    modules, files = _probe(*SHARED_TOOL_MODULES)
    assert set(SHARED_TOOL_MODULES) <= modules and "carved_reach" in modules
    # The command is loaded by path, so only its file shows that it ran.
    assert {RELEASE_COMMAND, f"{RELEASE_TOOLS}/release.py"} <= set(files)
    assert loaded_family_code(modules, files) == []


def test_a_family_file_loaded_by_path_is_found() -> None:
    planted = "tests/hermes_runtime_contracts/__init__.py"
    modules, files = _probe(planted)
    assert loaded_family_code(modules, files) == [planted]


# --- the reader alone --------------------------------------------------------


_ALONE_PROBE = textwrap.dedent(
    """
    import hashlib, sys
    from pathlib import Path

    home, repo, commit = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    checkout = Path(sys.argv[4]).resolve()
    sys.path[:] = [str(home)] + [
        entry for entry in sys.path
        if entry and not Path(entry).resolve().is_relative_to(checkout)
    ]
    from scripts.contract_files.content import resolve_git_object
    from scripts.contract_files.loader import load_yaml_document

    for module in list(sys.modules.values()):
        location = getattr(module, "__file__", None) or ""
        assert not Path(location).resolve().is_relative_to(checkout), location
    document = load_yaml_document(home / "contract.yaml")
    assert document == {"kind": "example-contract", "version": 1}, document
    resolved = resolve_git_object(repo, commit, "contracts/example.yaml")
    assert resolved.data == (repo / "contracts/example.yaml").read_bytes()
    assert resolved.digest == "sha256:" + hashlib.sha256(resolved.data).hexdigest()
    print("ok")
    """
)


def _git(repo: Path, *arguments: str) -> str:
    # No ambient GIT_* variable may point these commands at another repository.
    environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    return subprocess.run(
        [
            "git",
            "-c", "user.name=Shared Tools Test",
            "-c", "user.email=shared-tools@example.invalid",
            "-c", "commit.gpgsign=false",
            "-c", "init.defaultBranch=main",
            "-C", str(repo),
            *arguments,
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
        env=environment,
    ).stdout.strip()


def test_the_reader_works_alone(tmp_path: Path) -> None:
    home = tmp_path / "component"
    shutil.copytree(ROOT / READER, home / READER, ignore=shutil.ignore_patterns("__pycache__"))
    (home / "scripts/__init__.py").write_text("", encoding="utf-8")
    copied = sorted(path.relative_to(home).as_posix() for path in home.rglob("*") if path.is_file())
    assert copied == [
        "scripts/__init__.py",
        f"{READER}/__init__.py",
        f"{READER}/content.py",
        f"{READER}/loader.py",
    ]
    (home / "contract.yaml").write_text("kind: example-contract\nversion: 1\n", encoding="utf-8")

    repo = home / "repo"
    (repo / "contracts").mkdir(parents=True)
    (repo / "contracts/example.yaml").write_bytes(b"kind: example\nitems: [1, 2]\n")
    _git(repo, "init", "--quiet")
    _git(repo, "add", "contracts/example.yaml")
    _git(repo, "commit", "--quiet", "--no-verify", "-m", "example")
    commit = _git(repo, "rev-parse", "HEAD")

    completed = subprocess.run(
        [sys.executable, "-c", _ALONE_PROBE, str(home), str(repo), commit, str(ROOT)],
        capture_output=True,
        text=True,
        cwd=home,
        timeout=60,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    assert completed.stdout.strip() == "ok"

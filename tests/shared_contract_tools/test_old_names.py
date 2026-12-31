"""The old names of the four moved modules still work, and say so.

`separate-shared-contract-tools` keeps each old name in the Hermes package
until a breaking release. It must hand over the new module itself, so errors
and replaced functions cross between the names, and it must give a warning
that Python shows by default. Each case runs in a fresh interpreter, because
the warning is given only on the first import.

This is the one file that may spell the old names out.
"""

from __future__ import annotations

import os
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]

# old name, new name, its error class, a call that raises it, a function
MODULES = (
    (
        "scripts.hermes_runtime_validation.loader",
        "scripts.contract_files.loader",
        "YamlLoadError",
        'module.load_yaml_bytes(b"a: &x 1\\nb: *x\\n", "probe.yaml")',
        "load_yaml_document",
    ),
    (
        "scripts.hermes_runtime_validation.content",
        "scripts.contract_files.content",
        "ContentResolutionError",
        'module.normalize_repository_path("../escape")',
        "resolve_git_object",
    ),
    (
        "scripts.hermes_runtime_validation.release",
        "scripts.contract_release.release",
        "ReleaseDependencyError",
        'module.build_release_inventory(Path("no-such-repository"), bundle_tag="contract-v0.0")',
        "build_release_inventory",
    ),
    (
        "scripts.hermes_runtime_validation.domain_regression",
        "scripts.contract_release.domain_regression",
        "DomainRegressionDependencyError",
        'module.build_repository_resolver({"not canonical": Path(".")}, None)',
        "validate_domain_regression",
    ),
)
FORMS = ("import", "from-package", "from-module", "import_module")

_PROBE = textwrap.dedent(
    """
    import importlib
    import sys
    from pathlib import Path

    root, old, new_name, error, raiser, function, first = sys.argv[1:]
    sys.path.insert(0, root)
    package, _, leaf = old.rpartition(".")
    forms = {
        "import": f"import {old}\\nmodule = {old}",
        "from-package": f"from {package} import {leaf} as module",
        "from-module": f"from {old} import {function} as attribute\\n"
        f"module = sys.modules[{old!r}]",
        "import_module": f"module = importlib.import_module({old!r})",
    }

    def run(form, filename="<form>"):
        namespace = {"importlib": importlib, "sys": sys}
        exec(compile(forms[form], filename, "exec"), namespace)
        return namespace

    # The first import of the old name runs the alias, as code in a file
    # called importer.py, so the warning can be traced to it.
    first_namespace = run(first, "importer.py")
    new = importlib.import_module(new_name)
    for form in forms:
        assert run(form)["module"] is new, form
    assert first_namespace["module"] is new
    assert sys.modules[old] is new
    assert getattr(importlib.import_module(package), leaf) is new
    if first == "from-module":
        assert first_namespace["attribute"] is getattr(new, function)

    old_module = importlib.import_module(old)
    for raised_through, caught_through in ((old_module, new), (new, old_module)):
        try:
            eval(raiser, {"module": raised_through, "Path": Path})
        except getattr(caught_through, error):
            pass
        else:
            raise AssertionError(f"{raiser} raised nothing")

    original = getattr(new, function)
    def replacement(*arguments, **keywords):
        return "replaced"
    setattr(old_module, function, replacement)
    assert getattr(new, function) is replacement
    setattr(new, function, original)
    assert getattr(old_module, function) is original
    print("ok")
    """
)


def _run(program: str, *arguments: str) -> subprocess.CompletedProcess[str]:
    # The default warning filters, whatever the calling environment sets.
    environment = {key: value for key, value in os.environ.items() if key != "PYTHONWARNINGS"}
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    completed = subprocess.run(
        [sys.executable, "-c", program, str(ROOT), *arguments],
        capture_output=True,
        text=True,
        cwd=ROOT,
        env=environment,
        timeout=60,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    return completed


@pytest.mark.parametrize("first", FORMS)
@pytest.mark.parametrize(
    ("old", "new", "error", "raiser", "function"),
    MODULES,
    ids=[row[0].rsplit(".", 1)[1] for row in MODULES],
)
def test_an_old_name_is_the_new_module_and_warns(
    old: str, new: str, error: str, raiser: str, function: str, first: str
) -> None:
    completed = _run(_PROBE, old, new, error, raiser, function, first)
    assert completed.stdout.strip() == "ok"

    warnings = [line for line in completed.stderr.splitlines() if "Warning: " in line]
    assert len(warnings) == 1, completed.stderr
    location, category, message = warnings[0].split(": ", 2)
    assert category == "FutureWarning"
    assert old in message and new in message
    # An import statement is blamed for the warning. Python's own importlib
    # stands between `import_module` and the alias, so that form is not.
    if first != "import_module":
        assert location == "importer.py:1"


def test_the_new_names_give_no_warning() -> None:
    program = textwrap.dedent(
        """
        import importlib, sys
        sys.path.insert(0, sys.argv[1])
        for name in sys.argv[2:]:
            importlib.import_module(name)
        """
    )
    completed = _run(program, *(row[1] for row in MODULES))
    assert completed.stderr == ""

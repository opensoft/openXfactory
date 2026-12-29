"""Resolve public runtime packages from the consuming assemblies' committed gitlinks."""

from functools import cache
from importlib.machinery import FileFinder, SourceFileLoader
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MOUNTS = {
    "openxmuscle": ("components/openXmuscle",),
    "openxmesh": ("components/openXmesh",),
    "openxmind": ("components/openXmind",),
    "openxfoundry": ("components/openXmuscle", "components/openXfoundry"),
}


class ComponentError(ImportError):
    """A required public component is missing or differs from its pin."""


def git(root, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    try:
        return subprocess.check_output(
            ["git", "--no-replace-objects", *args], cwd=root, env=env
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise ComponentError(f"Cannot verify component checkout at {root}") from exc


def selected(parent, mount):
    child = parent / mount
    if child.resolve() != child or not (child / ".git").exists():
        raise ComponentError(f"Initialize {mount}: git submodule update --init --recursive -- components")
    entry = git(parent, "ls-tree", "HEAD", "--", mount).rstrip(b"\n")
    expected = b"160000 commit " + git(child, "rev-parse", "HEAD").strip() + b"\t" + mount.encode()
    if entry != expected:
        raise ComponentError(f"Checkout differs from gitlink for {mount}")
    return child


def code_root(name, root=ROOT):
    if name not in MOUNTS:
        raise ComponentError("Unknown component")
    for mount in (*MOUNTS[name], "code"):
        root = selected(root, mount)
    if git(root, "status", "--porcelain", "--untracked-files=all", "--ignore-submodules=none"):
        raise ComponentError(f"Uncommitted changes in {name} code")
    return root


class _PinnedSource(SourceFileLoader):
    """Ignore bytecode caches, including unchecked .pyc files on a clean tree."""

    def get_code(self, fullname):
        return self.source_to_code(self.get_data(self.path), self.path)


@cache
def load(name):
    """Import by absolute origin without adding a search path or trying a fallback."""
    source = code_root(name) / "src" / name
    init = source / "__init__.py"
    if not init.is_file() or init.resolve() != init:
        raise ComponentError(f"Missing package {name}")
    if any(key == name or key.startswith(name + ".") for key in tuple(sys.modules)):
        raise ComponentError(f"Foreign package already loaded for {name}")
    # These packages are flat. Restrict sibling imports to their .py sources.
    finder = FileFinder(str(source), (_PinnedSource, [".py"]))
    sys.path_importer_cache[str(source)] = finder
    spec = spec_from_file_location(name, init, loader=_PinnedSource(name, str(init)))
    module = module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.path_importer_cache.pop(str(source), None)
        for key in tuple(sys.modules):
            if key == name or key.startswith(name + "."):
                del sys.modules[key]
        raise
    return module

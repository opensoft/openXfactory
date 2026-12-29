"""Domain repositories whose report name changed, old name to new name.

A finding is keyed `(family, repo, path)`, and `repo` is the checkout's
directory name. When a repository is renamed, reports and dispositions written
before the rename still carry the old name, so an exact comparison sees a
repository it has never scanned.

Add an entry only for a repository that was RENAMED. A repository that is new
to the aggregation has no earlier findings to match and must still be refused
by the `previous-report-identity-mismatch` check.
"""

from __future__ import annotations

from collections.abc import Collection

RENAMED_REPOS = {
    "AdxFactory": "adXfactory",
    "LedgerxFactory": "ledgerXfactory",
    "MedxFactory": "medXfactory",
    "OpsxFactory": "opsXfactory",
}


def renames_for(current: Collection[str],
                recorded: Collection[str] = ()) -> dict[str, str]:
    """The renames that apply when reading an older record in this run.

    `current` is the set of names this run covers and `recorded` the set the
    older record was stamped with, where it has one. A rename applies only
    when this run covers the new name and not the old one, so a checkout still
    using the old directory names is read exactly as before. It does not apply
    when the record already names the new repository: the two names were then
    separate entries, and merging them would mix their findings.
    """
    return {old: new for old, new in RENAMED_REPOS.items()
            if new in current and old not in current and new not in recorded}


def rename_entries(entries: list, current: Collection[str]) -> list:
    """Recorded catalog entries under the names this run uses.

    Returns copies where a rename applies and never edits a recorded entry:
    the catalog's stored runs are immutable and their ids address their bytes.
    """
    recorded = {entry["repo"] for entry in entries
                if isinstance(entry, dict) and isinstance(entry.get("repo"), str)}
    renames = renames_for(current, recorded)
    return [{**entry, "repo": renames[entry["repo"]]}
            if isinstance(entry, dict) and isinstance(entry.get("repo"), str)
            and entry["repo"] in renames else entry
            for entry in entries]

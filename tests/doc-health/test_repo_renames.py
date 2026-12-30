"""A renamed repository is compared with its own earlier findings.

On 2026-11-10 the aggregation's `OpsxFactory` checkout became `opsXfactory`.
Every nightly from 2026-11-11 then stopped with `REFUSE
previous-report-identity-mismatch`, because the last report on main was stamped
with the old name. These tests hold both halves: a declared rename is followed,
and an undeclared repository is still refused.
"""

from __future__ import annotations

import shutil
from datetime import date
from types import SimpleNamespace

import pytest

from conftest import AS_OF, FIXTURES

from doc_health import (ERROR, Finding, catalog, catalog_dispatch,
                        document_catalog, promotion_fidelity, report, runner)
from doc_health.families import _RATIFIED_PROVENANCE, _grandfather_cites
from doc_health.repo_renames import (RENAMED_REPOS, rename_entries,
                                     renames_for)

STRAY = "docs/stray.md"


def _aggregation(tmp_path, name, *, keep_finding=True):
    """An aggregation with one domain checkout carrying one contested error."""
    repo = tmp_path / "agg" / "xFactories" / name
    shutil.copytree(FIXTURES / "location-conformance" / "alpha", repo)
    (repo / ".git").write_text("gitdir: ../x\n", encoding="utf-8")
    if not keep_finding:
        (repo / STRAY).unlink()
    return tmp_path / "agg"


def _baseline(tmp_path, *repos, stamp=None):
    """A prior report holding the contested finding once per named repo."""
    findings = [Finding(ERROR, "location-conformance", repo, STRAY,
                        "brainstorm document outside ideation/brainstorm/",
                        "move it under ideation/brainstorm/",
                        resolution="contested") for repo in repos]
    path = tmp_path / "previous.md"
    path.write_text(report.render(
        date(2026, 7, 8), findings, [], [], [], 0, [], [],
        repo_slugs=frozenset(stamp or repos)), encoding="utf-8")
    return path


def _run(tmp_path, agg, prev):
    out = tmp_path / "report.md"
    assert runner.main([
        "--repo-root", str(agg), "--family", "location-conformance",
        "--as-of", AS_OF.isoformat(), "--previous-report", str(prev),
        "--report-out", str(out)]) == 0
    return out.read_text(encoding="utf-8")


@pytest.mark.parametrize("old, new", sorted(RENAMED_REPOS.items()))
def test_a_persisting_finding_is_not_new_after_a_rename(tmp_path, old, new):
    text = _run(tmp_path, _aggregation(tmp_path, new),
                _baseline(tmp_path, old))
    assert f"repo={new} path={STRAY}" in text  # the finding is still there
    assert "New regressions vs previous report: 0." in text
    assert "family=uncited-resolution" not in text
    assert f"Repo-Identity: {new}" in text


def test_a_resolved_finding_still_owes_its_citation_after_a_rename(tmp_path):
    text = _run(tmp_path,
                _aggregation(tmp_path, "opsXfactory", keep_finding=False),
                _baseline(tmp_path, "OpsxFactory"))
    assert "family=uncited-resolution repo=opsXfactory" in text


def test_a_citation_recorded_under_the_old_name_still_counts(tmp_path):
    agg = _aggregation(tmp_path, "opsXfactory", keep_finding=False)
    (agg / "health").mkdir()
    (agg / "health" / "dispositions.yaml").write_text(
        "- family: location-conformance\n  repo: OpsxFactory\n"
        f"  path: {STRAY}\n  cite: ruled\n", encoding="utf-8")
    text = _run(tmp_path, agg, _baseline(tmp_path, "OpsxFactory"))
    assert "family=uncited-resolution" not in text


def test_an_undeclared_repository_is_still_refused(tmp_path):
    agg = _aggregation(tmp_path, "opsXfactory")
    new_child = agg / "xFactories" / "brandNew"
    shutil.copytree(agg / "xFactories" / "opsXfactory", new_child)
    with pytest.raises(SystemExit) as refused:
        _run(tmp_path, agg, _baseline(tmp_path, "OpsxFactory"))
    assert "REFUSE previous-report-identity-mismatch" in str(refused.value)
    assert "not covered by the baseline: brandNew." in str(refused.value)


def test_a_rename_applies_only_when_it_is_unambiguous():
    assert renames_for({"opsXfactory"}) == {"OpsxFactory": "opsXfactory"}
    assert renames_for({"OpsxFactory"}) == {}  # old checkout, read as before
    assert renames_for({"OpsxFactory", "opsXfactory"}) == {}
    assert renames_for({"opsXfactory"}, {"OpsxFactory", "opsXfactory"}) == {}


def test_both_disposition_readers_follow_a_rename(tmp_path):
    (tmp_path / "health").mkdir()
    path = "openspec/changes/archive/2026-09-04-x/review/ratification.md"
    (tmp_path / "health" / "dispositions.yaml").write_text(
        f"- family: {_RATIFIED_PROVENANCE}\n  repo: OpsxFactory\n"
        f"  path: {path}\n  date: 2026-09-10\n  cite: ruled\n",
        encoding="utf-8")
    ctx = SimpleNamespace(agg_root=tmp_path, repo_paths={"opsXfactory": None})
    assert promotion_fidelity.load_dispositions(
        ctx, _RATIFIED_PROVENANCE) == {("opsXfactory", path, None)}
    assert _grandfather_cites(ctx) == {("opsXfactory", path): "ruled"}
    ctx.repo_paths = {"OpsxFactory": None}
    assert _grandfather_cites(ctx) == {("OpsxFactory", path): "ruled"}


def test_recorded_entries_are_renamed_in_a_copy():
    recorded = [{"repo": "OpsxFactory", "path": "a.md"},
                {"repo": "openxFactory", "path": "b.md"}, "malformed"]
    assert rename_entries(recorded, {"opsXfactory", "openxFactory"}) == [
        {"repo": "opsXfactory", "path": "a.md"},
        {"repo": "openxFactory", "path": "b.md"}, "malformed"]
    assert recorded[0]["repo"] == "OpsxFactory"  # stored runs are immutable


def test_the_document_catalog_follows_a_rename(tmp_path, monkeypatch):
    """Without this, every document of a renamed repository is reported twice:
    once as uncatalogued and once as an entry whose document is gone."""
    entry = {"repo": "OpsxFactory", "path": "docs/a.md", "content_hash": "h",
             "facet_assignments": [{"facet": "topic_tags"}]}
    stored = {"repos": {"OpsxFactory": {"entries": [entry]}}}
    monkeypatch.setattr(catalog, "load_snapshot", lambda root: stored)
    ctx = SimpleNamespace(catalog_root=tmp_path,
                          repo_paths={"opsXfactory": tmp_path})
    assert list(document_catalog._catalogued_key_map(ctx)) == [
        ("opsXfactory", "docs/a.md")]
    assert list(document_catalog._persisted_snapshot_repos(ctx)) == [
        "opsXfactory"]

    # The next recorded run keeps what was already known about the document.
    current = [{"repo": "opsXfactory", "path": "docs/a.md",
                "content_hash": "h"}]
    monkeypatch.setattr(catalog, "mechanical_entries", lambda inv: current)
    monkeypatch.setattr(catalog_dispatch, "_effective_taxonomy",
                        lambda *_: {"digest": "d"})
    monkeypatch.setattr(catalog_dispatch.cataloger, "select",
                        lambda *_args, **_kw: [])
    state = catalog_dispatch._recompute(
        ctx.repo_paths, [], tmp_path, None, 1)
    assert state["base_entries"][0]["facet_assignments"] == [
        {"facet": "topic_tags"}]
    assert not state["diff"].added and not state["diff"].deleted
    assert entry["repo"] == "OpsxFactory"

"""Check coverage and isolation through the raw, shared and archive boundaries."""
from datetime import date
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from scripts.migration_assurance import rehearsal


CHANGE = "2026-08-04-add-dated"
PROPOSAL = Path("openspec/changes") / CHANGE / "proposal.md"
SPEC = Path("openspec/specs/area/launch/spec.md")


def _response(items, **fields):
    failed = sum(row["valid"] is False for row in items)
    totals = {"items": len(items), "failed": failed, "passed": len(items) - failed}
    return SimpleNamespace(returncode=int(bool(failed)),
                           stdout=json.dumps(dict(items=items, summary={"totals": totals}, **fields)))


@pytest.fixture
def run(tmp_path, monkeypatch):
    """Exercise real disposable trees with controlled subprocess responses."""
    left, right = tmp_path / "left", tmp_path / "right"
    for tree in (left, right):
        for path in (PROPOSAL, SPEC, Path("openspec/specs") / CHANGE / "spec.md",
                     Path("openspec/changes/archive/history/proposal.md")):
            (tree / path).parent.mkdir(parents=True, exist_ok=True)
            (tree / path).write_text("pristine")
    monkeypatch.setattr(rehearsal, "pair", lambda *_: {"baseline": {}, "candidate": {}})
    monkeypatch.setattr(rehearsal, "install", lambda *_: ("openspec", {}))

    def execute(*, change_rows=None, gate=0, drift=None, extra_spec=False,
                archived_spec=None, root_for=None):
        if extra_spec:
            extra = right / "openspec/specs/extra/spec.md"
            extra.parent.mkdir()
            extra.write_text("new")
        calls = []

        def invoke(out, argv, cwd, env):
            out.mkdir(parents=True)
            stage, cli, label = out.name, out.parent.name, out.parent.parent.name
            assert cwd not in (left, right)
            assert (cwd / SPEC).read_text() == "pristine"
            if stage != "post":
                assert (cwd / PROPOSAL).read_text() == "pristine"
            if stage == drift and cli == "candidate":
                (cwd / SPEC).write_text("mutated")
            if stage == "shared":
                assert str(argv[argv.index("--repo") + 1]) == str(cwd)
                code = gate if (label, cli) == ("original", "candidate") else 0
                return SimpleNamespace(returncode=code,
                                       stdout=rehearsal.completion(cwd, code).encode())
            if stage == "archive":
                calls.append(cli)
                moved = cwd / "openspec/changes/archive" / CHANGE
                (cwd / PROPOSAL.parent).rename(moved)
                if archived_spec:
                    path = cwd / archived_spec
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text("new canonical obligation")
                if cli == "candidate" and drift == "packet":
                    (moved / "proposal.md").write_text("changed")
                if cli == "candidate" and drift == "history":
                    (moved.parent / "history/proposal.md").unlink()
                payload = {"archive": {"change": CHANGE, "archivedAs": CHANGE}}
                return SimpleNamespace(returncode=0, stdout=json.dumps(payload))
            rows = [dict(type="spec", id="area/launch", valid=True),
                    dict(type="spec", id=CHANGE, valid=True)]
            if stage == "raw":
                rows.append(dict(type="change", id=CHANGE, valid=True))
            if (cwd / "openspec/specs/extra/spec.md").exists():
                rows.append(dict(type="spec", id="extra", valid=True))
            if change_rows:
                change_rows(stage, cli, label, rows)
            root = root_for(stage, cwd) if root_for else {"path": str(cwd.resolve())}
            return _response(rows, root=root)

        monkeypatch.setattr(rehearsal, "invoke", invoke)
        report = {"blocks": [], "review": []}
        rehearsal.rehearse(tmp_path, tmp_path, left, right, None, "example/factory.git", report)
        assert calls == ["original", "revised", "candidate"]
        return report

    return execute


def test_distinct_inventories_allow_same_id_in_different_types(run):
    report = run(extra_spec=True)
    assert not report["blocks"]
    assert report["review"] == [[CHANGE, "Compare original and revised canonical archive outputs"]]
    for cli in ("baseline", "candidate"):
        original = report["validation"]["original_" + cli]
        revised = report["validation"]["revised_" + cli]
        assert original["items"] == [("change", CHANGE), ("spec", CHANGE), ("spec", "area/launch")]
        assert revised["items"] == original["items"] + [("spec", "extra")]
    assert report["archives"][CHANGE]["candidate"]["post_archive"]["totals"]["items"] == 3


@pytest.mark.parametrize("when", ["raw", "post"])
@pytest.mark.parametrize("bad_root", [None, [], {}, {"path": 1}, {"path": "."},
                                     {"path": "/different/checkout"}])
def test_validation_root_must_name_its_disposable_tree(run, when, bad_root):
    def root_for(stage, cwd):
        return bad_root if stage == when else {"path": str(cwd.resolve())}

    with pytest.raises(ValueError, match="Unverifiable validation root"):
        run(root_for=root_for)


UNCOVERED = ["openspec/specs/spec.md", "openspec/specs/.hidden/spec.md",
             "openspec/specs/area/.hidden/child/spec.md"]


@pytest.mark.parametrize("path", UNCOVERED)
def test_uncovered_canonical_spec_alongside_nested_capability(tmp_path, monkeypatch, path):
    for target in (tmp_path / path, tmp_path / SPEC):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("canonical obligation")
    # A receipt without an optional root still has to account for every path.
    response = _response([dict(type="spec", id="area/launch", valid=True)])
    monkeypatch.setattr(rehearsal, "invoke", lambda *_: response)
    receipt = rehearsal.validate(tmp_path, tmp_path, "openspec", {})
    assert receipt["coverage_errors"] == [f"Uncovered canonical spec {path}"]


@pytest.mark.parametrize("path", UNCOVERED)
def test_matching_archive_outputs_cannot_hide_new_uncovered_spec(run, path):
    # No input inventory or output diff can see a gap shared by all three runs.
    report = run(archived_spec=path)
    assert report["blocks"] == [
        [CHANGE, f"{label} post-archive coverage: Uncovered canonical spec {path}"]
        for label in ("original", "revised", "candidate")]


@pytest.mark.parametrize("cli", ["baseline", "candidate"])
@pytest.mark.parametrize("operation", ["omit", "duplicate", "substitute", "skip", "empty"])
def test_bad_coverage_blocks_even_when_counts_agree(run, cli, operation):
    def alter(stage, version, label, rows):
        if stage != "raw" or cli != version:
            return
        if operation == "omit":
            rows.pop()
        elif operation == "duplicate":
            rows[0] = rows[1]
        elif operation == "substitute":
            rows[0]["id"] = "replacement"
        elif operation == "skip":
            rows[0]["skipped"] = True
        else:
            rows.clear()

    report = run(change_rows=alter)
    assert {label for label, _ in report["blocks"]} == {"original", "revised"}
    assert all(cli + " validation coverage" in message for _, message in report["blocks"])


@pytest.mark.parametrize("field,value", [
    ("type", "packet"), ("id", []), ("id", " "), ("valid", "false"), ("valid", 1),
])
def test_reject_malformed_item(run, field, value):
    with pytest.raises(ValueError, match="Invalid validation item"):
        run(change_rows=lambda *args: args[-1][0].update({field: value}))


@pytest.mark.parametrize("gate", [1, 2, -15])
def test_only_ordinary_original_candidate_failure_is_expected(run, gate):
    def fail_original(stage, cli, label, rows):
        if (stage, cli, label) == ("raw", "candidate", "original"):
            rows[0]["valid"] = False

    report = run(change_rows=fail_original, gate=gate)
    assert bool(report["blocks"]) == (gate != 1)
    assert report["validation"]["original_candidate"]["failed"] == [["spec", "area/launch"]]


def test_shared_failure_with_passing_raw_receipt_blocks(run):
    assert run(gate=1)["blocks"] == [["original", "candidate shared gate exit 1"]]


def test_missing_shared_exit_is_incomplete(run):
    with pytest.raises(ValueError, match="Incomplete shared gate"):
        run(gate=None)


@pytest.mark.parametrize("stage", ["raw", "shared", "post"])
def test_mutating_validation_blocks_without_contaminating_next_trial(run, stage):
    report = run(drift=stage)
    assert report["blocks"]
    assert all("validation modified its input" in message for _, message in report["blocks"])


def test_post_archive_original_failure_requires_review(run):
    def fail_post(stage, cli, label, rows):
        if stage == "post" and cli == "original":
            rows[0]["valid"] = False

    report = run(change_rows=fail_post)
    assert not report["blocks"]
    assert report["review"] == [[CHANGE, "original post-archive strict failure"]]


def test_post_archive_omission_blocks_even_on_original(run):
    def omit(stage, cli, label, rows):
        if stage == "post" and cli == "original":
            rows.pop(0)

    assert run(change_rows=omit)["blocks"] == [
        [CHANGE, "original post-archive coverage: Missing spec/area/launch"]]


def test_archive_destination_follows_date_prefix_rule():
    days = date(2026, 8, 3), date(2026, 8, 4)
    for name, folder in (("add-dated", CHANGE), ("add-dated", "2026-08-03-add-dated"),
                         (CHANGE, CHANGE)):
        payload = {"change": name, "archivedAs": folder}
        assert rehearsal._archive_folder(name, payload, *days) == folder
    for name, folder in ((CHANGE, "2026-08-04-" + CHANGE), ("add-dated", "add-dated"),
                         ("add-dated", "2099-99-99-add-dated"),
                         ("add-dated", "2026-08-05-add-dated")):
        with pytest.raises(ValueError, match="Unverifiable archive destination"):
            rehearsal._archive_folder(name, {"change": name, "archivedAs": folder}, *days)


def test_successful_archive_records_verified_destination(run):
    rows = run()["archives"][CHANGE]
    for label in ("original", "revised", "candidate"):
        assert rows[label]["archived_as"] == CHANGE


@pytest.mark.parametrize("when", ["raw", "post"])
@pytest.mark.parametrize("level", ["error", "WARNING", "unknown", None])
def test_blocking_issue_conflicts_with_success_even_after_archive(run, when, level):
    def contradictory(stage, cli, label, rows):
        if stage == when and cli == "candidate":
            rows[0]["issues"] = [{"level": level, "message": "missing requirement"}]

    with pytest.raises(ValueError, match="Contradictory valid result"):
        run(change_rows=contradictory)


def test_info_does_not_invalidate_success(run):
    def warn(stage, cli, label, rows):
        rows[0]["issues"] = [{"level": "INFO", "message": "notice"}]

    assert not run(change_rows=warn)["blocks"]


@pytest.mark.parametrize("key,value", [("items", True), ("failed", False), ("passed", 1.0)])
def test_totals_must_be_integers(tmp_path, monkeypatch, key, value):
    response = _response([dict(type="spec", id="one", valid=True)])
    body = json.loads(response.stdout)
    body["summary"]["totals"][key] = value
    response.stdout = json.dumps(body)
    monkeypatch.setattr(rehearsal, "invoke", lambda *_: response)
    with pytest.raises(ValueError, match="Unexpected strict validation result"):
        rehearsal.validate(tmp_path, tmp_path, "openspec", {})


def test_duplicate_json_field_is_incomplete(tmp_path, monkeypatch):
    response = SimpleNamespace(returncode=0, stdout='{"items": [], "items": []}')
    monkeypatch.setattr(rehearsal, "invoke", lambda *_: response)
    with pytest.raises(ValueError, match="Duplicate key"):
        rehearsal.validate(tmp_path, tmp_path, "openspec", {})


@pytest.mark.parametrize("target", ["original", "revised"])
def test_disposition_does_not_satisfy_revised_candidate_strict_check(run, target):
    def fail_raw(stage, cli, label, rows):
        if (stage, cli, label) == ("raw", "candidate", target):
            rows[0]["valid"] = False

    report = run(change_rows=fail_raw)
    assert bool(report["blocks"]) == (target == "revised")
    assert bool(report["review"]) == (target == "original")


@pytest.mark.parametrize("target", ["packet", "history"])
def test_cached_preservation_hashes_detect_changes_after_archive(run, target):
    report = run(drift=target)
    assert report["blocks"] == [[CHANGE, "candidate " + (
        "altered the archived packet" if target == "packet"
        else "altered unrelated history or customizations")]]


def test_pristine_inputs_hashed_once_per_revision(run, monkeypatch, tmp_path):
    original = rehearsal._hashes
    reads = []

    def record(root, *args):
        if root in (tmp_path / "left", tmp_path / "right"):
            reads.append(root.name)
        return original(root, *args)

    monkeypatch.setattr(rehearsal, "_hashes", record)
    assert not run()["blocks"]
    assert reads == ["left", "right"]


def test_missing_coverage_receipt_never_counts_as_validation(run, monkeypatch):
    def partial(*_):
        return {"exit": 0, "totals": {"items": 1, "passed": 1, "failed": 0}}

    monkeypatch.setattr(rehearsal, "validate", partial)
    report = run()
    assert len(report["blocks"]) == 4
    assert all("Missing validation coverage receipt" in message for _, message in report["blocks"])


def test_rehearsal_output_rejects_directory_links(tmp_path):
    target = tmp_path / "real"
    target.mkdir()
    (tmp_path / "linked").symlink_to(target, target_is_directory=True)
    with pytest.raises(ValueError, match="Unexpected entry"):
        rehearsal._hashes(tmp_path)

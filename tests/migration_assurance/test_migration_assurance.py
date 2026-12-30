"""Protect the difference between a clean rehearsal and authorization."""
import json
import subprocess

import pytest

from scripts.migration_assurance import command, inventory, rehearsal


SPEC = "openspec/specs/launch/spec.md"
PREFIX = "openspec/changes/revise/"
META = PREFIX + ".openspec.yaml"
PROPOSAL = PREFIX + "proposal.md"
TASKS = PREFIX + "tasks.md"
OLD = ("## Requirements\n### Requirement: Release\n"
       "Two independent humans SHALL approve within 30 seconds.\n"
       "#### Scenario: Human gate\n- **WHEN** production is selected\n"
       "- **THEN** a human MUST approve\n")
ORIGIN = "origin:\n  id: alpha\n  kind: ad_hoc\nrelated: [x]\nx-owned: true\n"
EXT = ORIGIN.replace("origin:", "x-origin:").replace("related:", "x-related:")
BASE = {SPEC: OLD, PROPOSAL: "Status: draft\n", META: ORIGIN, TASKS: "- [ ] review\n"}


def index(root, content):
    files = {}
    for path, body in content.items():
        target = root / path
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_text(body)
        files[path] = {"mode": "100644", "sha256": inventory.digest(body.encode())}
    return {"files": files}


def compare(tmp_path, before=BASE, **changes):
    left, right = tmp_path / "left", tmp_path / "right"
    after = {k: v for k, v in {**before, **changes}.items() if v is not None}
    return inventory.compare(index(left, before), index(right, after), left, right)


def test_unchanged_or_fenced_example(tmp_path):
    body = OLD + "~~~~\n### Requirement: Release\n```\n#### Scenario: Human gate\n~~~~\n"
    report = compare(tmp_path, {SPEC: body})
    assert not report["blocks"] and not report["review"]
    assert [t["status"] for t in report["trace"]] == ["unchanged"] * 2


@pytest.mark.parametrize(("old", "new"), [
    ("SHALL", "SHOULD"), ("independent ", ""), ("30", "60"),
    ("human MUST", "worker MAY"), ("production", "staging"),
    ("humans", "machines"), ("approve", "review"),
])
def test_same_heading_cannot_hide_changed_meaning(tmp_path, old, new):
    report = compare(tmp_path, **{SPEC: OLD.replace(old, new)})
    assert report["review"]
    assert any(t["status"] == "edited" for t in report["trace"])


@pytest.mark.parametrize("body", [
    None, "", OLD.split("####")[0], OLD.replace("Human gate", "Robot gate"),
    OLD + OLD, OLD + "#### Scenario: Human gate\n- **THEN** reject\n",
    OLD.replace("### Requirement:", "### Example:"),
])
def test_missing_or_ambiguous_behavior_blocks(tmp_path, body):
    assert compare(tmp_path, **{SPEC: body})["blocks"]


@pytest.mark.parametrize("path", [
    ".specify/integrations/manifest.json", ".github/CODEOWNERS",
    ".github/workflows/gate.yml", "scripts/merge_master/approval.py",
    "contracts/openspec-cli-pin.yaml", "stack.yaml", "omnigent/overlay-manifest.yaml",
    "openspec/changes/archive/2020-01-01-x/specs/launch/spec.md",
    PREFIX + "supporting-docs/original.md", "openspec/config.yaml", "templates/spec.md",
])
def test_customizations_and_history_are_protected(tmp_path, path):
    assert compare(tmp_path, {**BASE, path: "original"}, **{path: "modified"})["blocks"]


@pytest.mark.parametrize("body", ["- [x] review\n", "- [ ] new\n", "- [ ] review\n- [ ] extra\n"])
def test_task_truth(tmp_path, body):
    assert compare(tmp_path, **{TASKS: body})["blocks"]


def test_alias_projection_only_on_drafts(tmp_path):
    result = compare(tmp_path, **{META: EXT})
    assert not result["blocks"] and result["review"]


@pytest.mark.parametrize("body", [
    EXT.replace("[x]", "[y]"), EXT.replace("alpha", "beta"),
    EXT.replace("true", "false"), EXT + "origin: {}\n",
    EXT + "x-origin: {}\n", EXT + "x-related: []\n", "x-origin: [", "",
    EXT.replace("  kind:", "  # changed evidence\n  kind:"),
])
def test_lost_or_ambiguous_provenance(tmp_path, body):
    assert compare(tmp_path, **{META: body})["blocks"]


@pytest.mark.parametrize("status", ["ratified", "unknown", "draft\nRatified: yesterday"])
def test_original_approval_controls_reader(tmp_path, status):
    before = {**BASE, PROPOSAL: f"Status: {status}\n"}
    assert compare(tmp_path, before, **{META: EXT})["blocks"]


def test_snapshot_ignores_uncommitted_bytes_and_rejects_symlink(tmp_path):
    repo = tmp_path / "source"
    repo.mkdir()
    def git(*args):
        subprocess.run(["git", "-C", str(repo), "-c", "user.name=Test",
                        "-c", "user.email=test@example.invalid", *args], check=True)
    git("init", "-q")
    index(repo, BASE)
    git("add", "openspec")
    git("commit", "-qm", "fixture")
    (repo / SPEC).write_text("uncommitted")
    inventory.snapshot(repo, "HEAD", tmp_path/"snapshot")
    assert (tmp_path/"snapshot"/SPEC).read_text() == OLD
    assert (repo / SPEC).read_text() == "uncommitted"
    (repo / "openspec/link").symlink_to("specs")
    git("add", "openspec/link")
    git("commit", "-qm", "symlink")
    with pytest.raises(ValueError, match="Unsupported corpus"):
        inventory.snapshot(repo, "HEAD", tmp_path/"rejected")


def test_review_evidence_and_tampering(tmp_path):
    report = compare(tmp_path, **{SPEC: OLD.replace("human", "worker")})
    report.update(validation={}, archives={}, before="a", after="b")
    assert command.summarize(tmp_path, report) == 1
    assert report["verdict"] == "REVIEW" and report["release_authorized"] is False
    assert command.verify(tmp_path) == 0
    (tmp_path/"trace.json").write_text("[]")
    assert command.main(["verify", str(tmp_path)]) == 2


def test_behavior_checks_both_outcomes_and_commits(tmp_path):
    path = tmp_path / "cases.json"
    report = {"before": "a", "after": "b", "blocks": []}
    data = {"before": "a", "after": "b", "cases": {
        "authorized": dict(kind="positive", before="yes", after="yes", expected="yes"),
        "missing human": dict(kind="negative", before="no", after="yes", expected="no")}}
    rehearsal.save(path, data)
    command.behavior(path, report)
    assert report["blocks"][0][0] == "missing human"
    data["after"] = "c"
    rehearsal.save(path, data)
    with pytest.raises(ValueError, match="commit pair"):
        command.behavior(path, report)


@pytest.mark.parametrize("change", ["refusal", "dropped", "metadata", "post", "unrelated", "blank", "clean"])
def test_archive_triangles(tmp_path, monkeypatch, change):
    for tree in ("left", "right"):
        (tmp_path / tree / PREFIX).mkdir(parents=True)
    def archive(out, *args):
        out.mkdir(parents=True)
        candidate = out.name == "candidate"
        return ({"exit": int(candidate and change == "refusal"),
                 "unrelated_drift": candidate and change == "unrelated",
                 "packet_drift": ["proof"] if candidate and change == "metadata" else [],
                 "post_archive": {"exit": int(candidate and change == "post")}},
                {SPEC: b"lost\n" if candidate and change == "dropped" else
                 b"body\n\n" if candidate and change == "blank" else b"body\n"})
    monkeypatch.setattr(rehearsal, "archive", archive)
    report = dict(blocks=[], review=[], archives={})
    rehearsal.rehearse_archive("revise", tmp_path, tmp_path/"left", tmp_path/"right",
                               {"baseline": (), "candidate": ()}, report)
    assert bool(report["blocks"]) == (change not in ("blank", "clean"))
    assert bool(report["review"]) == (change == "blank")


def test_changed_candidate_policy_rejected(tmp_path):
    source = rehearsal.PIN
    target = tmp_path/"candidate.yaml"
    pin = rehearsal.strict_load(source.read_text())
    (tmp_path/pin["lockfile"]).write_bytes((source.parent/pin["lockfile"]).read_bytes())
    pin.update(version="99.0.0", dispositions=[])
    target.write_text(json.dumps(pin))
    with pytest.raises(ValueError, match="unchanged governance"):
        rehearsal.pair(target)


def test_no_operator_selection(tmp_path, monkeypatch):
    monkeypatch.delenv(rehearsal.SELECTOR, raising=False)
    assert command.main(["compare", "--repo", ".", "--before", "HEAD", "--after", "HEAD",
                         "--candidate-pin", str(rehearsal.PIN), "--output", str(tmp_path)]) == 2


def test_missing_cases_cannot_count_as_regression_evidence(tmp_path):
    artifact = tmp_path / "results.json"
    report = {"before": "a", "after": "b", "blocks": []}
    rehearsal.save(artifact, {"before": "a", "after": "b", "cases": {
        "one": dict(kind="positive", before="yes", after="yes", expected="yes")}})
    with pytest.raises(ValueError, match="both positive and negative"):
        command.behavior(artifact, report)


def test_no_automatic_approval_even_for_unchanged_comparison(tmp_path):
    report = compare(tmp_path)
    report.update(validation={}, archives={}, before="a", after="a")
    assert command.summarize(tmp_path, report) == 0
    assert not report["release_authorized"]


def test_omitted_prose_outside_requirement_needs_review(tmp_path):
    report = compare(tmp_path, {SPEC: "## Purpose\nRequired control\n" + OLD}, **{SPEC: OLD})
    assert report["review"]
    assert all(row["status"] == "unchanged" for row in report["trace"])


def test_duplicate_case_names_fail():
    with pytest.raises(ValueError, match="Duplicate key"):
        json.loads('{"allow": 0, "allow": 1}', object_pairs_hook=command.unique)

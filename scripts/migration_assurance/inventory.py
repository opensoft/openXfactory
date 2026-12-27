"""Read exact Git objects and conservatively classify migration differences."""

from __future__ import annotations

import difflib
import hashlib
import re
import subprocess
from collections import Counter
from pathlib import Path, PurePosixPath

from ..doc_health.packet_metadata import PacketMetadataError, read_packet


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(repo: Path, *args: str, data=None) -> bytes:
    return subprocess.run(
        ["git", "--no-replace-objects", "-C", str(repo), *args], input=data,
        stdout=subprocess.PIPE, check=True, timeout=180,
    ).stdout


def snapshot(repo: Path, ref: str, dest: Path) -> dict:
    """Materialize tracked OpenSpec blobs only. Do not run checkout filters or hooks."""
    oid = git(repo, "rev-parse", "--verify", "--end-of-options",
              ref + "^{commit}").decode().strip()
    inventory = {}
    blobs = []
    for item in git(repo, "ls-tree", "-rz", oid).split(b"\0"):
        if not item:
            continue
        fields, raw = item.split(b"\t", 1)
        mode, kind, blob = fields.decode().split()
        path = raw.decode("utf-8")
        inventory[path] = {"mode": mode, "oid": blob}
        if path == "openspec" or path.startswith("openspec/"):
            parts = path.split("/")
            if (kind != "blob" or mode not in ("100644", "100755")
                    or "\\" in path or any(p in ("", ".", "..", ".git") for p in parts)):
                raise ValueError(f"Unsupported corpus entry {path}")
            blobs.append((path, blob))
    if not blobs:
        raise ValueError(f"Empty OpenSpec corpus at {oid}")
    dest.mkdir()
    payload = git(repo, "cat-file", "--batch", data=b"".join(
        key.encode() + b"\n" for _, key in blobs))
    offset = 0
    for path, key in blobs:
        stop = payload.index(b"\n", offset)
        obj, kind, size = payload[offset:stop].decode().split()
        offset = stop + 1
        data = payload[offset:offset + int(size)]
        offset += len(data) + 1
        if obj != key or kind != "blob" or len(data) != int(size):
            raise ValueError(f"Incomplete Git object for {path}")
        inventory[path]["sha256"] = digest(data)
        target = dest / path
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_bytes(data)
    return {"commit": oid, "files": inventory}


SPEC = re.compile(r"openspec/(?:changes/[^/]+/)?specs/.+/spec\.md$")
PACKET = re.compile(r"openspec/changes/([^/]+)/(.+)$")
HEADER = re.compile(r"^(### Requirement|#### Scenario):\s*(.+?)\s*$")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})")
TASK = re.compile(r"^\s*[-*+]\s+\[([ xX])\]\s+(.+?)\s*$")
SIGNALS = re.compile(
    r"\b(?:SHALL(?: NOT)?|MUST(?: NOT)?|SHOULD(?: NOT)?|MAY(?: NOT)?|"
    r"never|only|unless|without|all|each|every|any|human|independent|"
    r"approval|approved|reject|deny|allow|production|executor|operator|"
    r"\d+(?:\.\d+)?(?:%|ms|s|h|d)?)\b|`[^`\n]+`", re.I,
)


def visible_lines(text):
    """Ignore headings and checkboxes inside fenced examples, including nested fences."""
    fence = ""
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{%d,}" % len(fence) + r"\s*", line):
                fence = ""
        elif match := FENCE.match(line):
            fence = match[1]
        else:
            yield number, line


def sections(text: str) -> dict:
    """Scope a scenario to its parent requirement. Refuse ambiguous matches."""
    rows = {}
    requirement = ""
    current = None
    lines = text.splitlines(keepends=True)
    for number, line in visible_lines(text):
        if not re.match(r"^#{1,4}\s", line):
            continue
        if current:
            rows[current]["end"] = number - 1
            current = None
        if re.match(r"^#{1,3}\s", line):
            requirement = ""
        match = HEADER.fullmatch(line)
        if not match:
            continue
        if match[1] == "### Requirement":
            requirement = match[2]
            current = (requirement, "")
        else:
            if not requirement:
                raise ValueError(f"Orphan scenario on line {number}")
            current = (requirement, match[2])
        if current in rows:
            raise ValueError(f"Duplicate heading on line {number}: {current}")
        rows[current] = {"line": number, "end": len(lines)}
    for row in rows.values():
        body = "".join(lines[row["line"] - 1:row["end"]])
        row["sha256"] = digest(body.encode())
        row["signals"] = dict(Counter(m[0].casefold() for m in SIGNALS.finditer(body)))
    return rows


def tasks(text):
    return [(match[1].lower(), match[2]) for _, line in visible_lines(text)
            if (match := TASK.match(line))]


def trace(path, old, new, report):
    try:
        before, after = sections(old), sections(new)
    except ValueError as exc:
        report["blocks"].append([path, str(exc)])
        return
    if (old and not before) or (new and not after):
        report["blocks"].append([path, "No traceable requirements"])
    for key in sorted(before.keys() | after.keys()):
        a, b = before.get(key), after.get(key)
        kind = "scenario" if key[1] else "requirement"
        if not b:
            status = "missing"
        elif not a:
            status = "added"
        elif a["sha256"] == b["sha256"]:
            status = "unchanged"
        else:
            status = "edited"
        record = {"path": path, "requirement": key[0], "scenario": key[1],
                  "kind": kind, "status": status, "before": a, "after": b}
        report["trace"].append(record)
        if status == "missing":
            report["blocks"].append([path, f"Missing {kind}: {key[1] or key[0]}"])
        elif status != "unchanged":
            reason = f"{status} {kind}: {key[1] or key[0]}"
            if a and a["signals"] != b["signals"]:
                reason += " (obligation, authority, literal or quantity signals differ)"
            report["review"].append([path, reason])


def draft(text: str) -> bool:
    statuses = re.findall(r"(?im)^status:[ \t]*(.*)$", text)
    return (len(statuses) == 1 and statuses[0].strip().casefold() == "draft"
            and not re.search(r"(?im)^(ratified|approved)(?: by)?:", text))


def metadata(path, old, new, editable, report):
    try:
        prior = read_packet(old) if old else None
        revised = read_packet(new)
    except PacketMetadataError as exc:
        report["blocks"].append([path, f"Invalid packet metadata: {exc}"])
        return
    if not editable:
        report["blocks"].append([path, "Approval-bound or unclassified metadata changed"])
    if not revised.get("origin"):
        report["blocks"].append([path, "Missing provenance"])
    if prior is not None:
        # A decoded equality alone could mask comments, scalar types or reflow.
        projected = re.sub(r"(?m)^(origin|related)(?=[ \t]*:)", r"x-\1", old)
        if prior != revised or new != projected:
            report["blocks"].append([path, "Provenance, links or original bytes changed"])


def compare(before, after, left: Path, right: Path):
    """All tracked files participate, even outside the OpenSpec directory."""
    report = {"blocks": [], "review": [], "trace": [], "changes": [], "diff": []}
    a, b = before["files"], after["files"]
    for path in sorted(a.keys() | b.keys()):
        packet = PACKET.fullmatch(path)
        history = path.startswith("openspec/changes/archive/")
        spec = SPEC.fullmatch(path) and not history
        changed = a.get(path) != b.get(path)
        if not changed and not spec:
            continue
        if changed:
            report["changes"].append({"path": path, "before": a.get(path), "after": b.get(path)})
            if path not in b or history or (path in a and a[path]["mode"] != b[path]["mode"]):
                report["blocks"].append([path, "Deletion, history edit or mode change"])
            if not (spec or packet) or history:
                if path == "README.md" and path in a and path in b:
                    report["review"].append([path, "Review documentation delta"])
                else:
                    report["blocks"].append([path, "Protected customization or evidence"])
                continue
            if packet and packet[2] not in (".openspec.yaml", "tasks.md", "proposal.md",
                                            "design.md") and not spec:
                report["blocks"].append([path, "Protected supporting document or packet file"])
                continue
        old = (left / path).read_bytes().decode() if path in a else ""
        new = (right / path).read_bytes().decode() if path in b else ""
        if spec:
            trace(path, old, new, report)
        if not changed:
            continue
        report["diff"].extend(difflib.unified_diff(
            old.splitlines(True), new.splitlines(True), "a/" + path, "b/" + path))
        report["review"].append([path, "Inspect full file diff including text outside headings"])
        if not packet:
            continue
        proposal = PurePosixPath("openspec", "changes", packet[1], "proposal.md")
        base = left if str(proposal) in a else right
        editable = (base/proposal).is_file() and draft((base/proposal).read_text())
        if not editable:
            report["review"].append([path, "Existing authority or status needs independent review"])
        if packet[2] == ".openspec.yaml":
            metadata(path, old, new, editable, report)
        elif packet[2] == "tasks.md":
            if path in a and (not tasks(old) or tasks(old) != tasks(new)):
                report["blocks"].append([path, "Unverifiable tasks or changed task identity or state"])
        elif packet[2] in ("proposal.md", "design.md"):
            if path in a or not editable:
                report["blocks"].append([path, "Existing decision or unverified new approval"])
    if not report["trace"]:
        report["blocks"].append(["openspec", "No traceable active corpus"])
    return report

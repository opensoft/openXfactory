"""Shared reader for OpenSpec packets and their staging provenance."""

from collections.abc import Iterable, Iterator
import hashlib
import io
from itertools import chain
import json
from pathlib import Path, PurePosixPath
import re
import tarfile

from . import recorded_rel
from .lines import split_keepends
from .release_tag_publication import _fence_state

# The CLI puts scripts/ on sys.path. Library callers import scripts.doc_health.
if __package__ == "doc_health":
    from frontmatter_strict import CEILING_BYTES, StrictFrontMatterError, strict_load
else:
    from ..frontmatter_strict import CEILING_BYTES, StrictFrontMatterError, strict_load


class PacketMetadataError(ValueError):
    """The packet cannot be interpreted without losing evidence."""


class PacketShapeError(PacketMetadataError):
    """A present YAML document has no top-level mapping."""

    def __init__(self, value):
        self.kind = "an empty document" if value is None else f"a {type(value).__name__}"
        super().__init__(
            f"parses as {type(value).__name__} and a change packet is a MAPPING")


def packet_text(path: Path) -> str:
    """Bound the original UTF-8 bytes before any text-mode newline conversion."""
    # Keep I/O and decoding errors distinct for the former-ID ownership sweep.
    with path.open("rb") as stream:
        raw = stream.read(CEILING_BYTES + 1)
    if len(raw) > CEILING_BYTES:
        raise PacketMetadataError(
            f"{path.name} exceeds the {CEILING_BYTES}-byte ceiling")
    return raw.decode("utf-8")


def read_packet(text: str) -> dict:
    """Resolve top-level extension aliases without changing stored declarations."""
    try:
        packet = strict_load(text, ".openspec.yaml")
    # Explicit YAML tags can raise native constructor errors, even for
    # short scalars. Callers distinguish live errors from unreadable history.
    except (StrictFrontMatterError, ValueError, TypeError, LookupError,
            AttributeError, OverflowError, RecursionError) as exc:
        raise PacketMetadataError(str(exc)) from exc
    if not isinstance(packet, dict):
        raise PacketShapeError(packet)
    # SafeLoader may construct a boolean, date or null even for a scalar
    # whose source text looks like a field name. Retention and disposition
    # must agree with the packet reader about which keys are declarations.
    if not all(isinstance(key, str) for key in packet):
        raise PacketMetadataError("packet keys must be strings")
    for key in ("origin", "related"):
        alternate = "x-" + key
        if alternate in packet:
            if key in packet:
                raise PacketMetadataError(f"both {key} and {alternate} were declared")
            packet[key] = packet.pop(alternate)
    if "origin" in packet and not isinstance(packet["origin"], dict):
        raise PacketMetadataError("origin must be a mapping")
    if not all(isinstance(key, str) for key in packet.get("origin", {})):
        raise PacketMetadataError("origin keys must be strings")
    return packet


STAGED_ID_RE = re.compile(r"^[A-Za-z0-9_.-]+:staging:[a-z0-9][a-z0-9-]*$")
_STAGING_HEADER = "Staging ID:"
_FRAGMENT = re.compile(r"(.+?)[ \t]+\(fragment [1-9][0-9]*\)")


def _header_value(text: str) -> str:
    value = text.strip()
    if len(value) >= 2 and value.startswith("`") and value.endswith("`"):
        return value[1:-1]
    return value


def verified_bundle_members(directory: Path, manifest: dict) -> dict[str, bytes]:
    """Read the exact compressed bytes we checked. Never extract to disk."""
    bundle = directory / "supporting-docs.tar.gz"
    if bundle.is_symlink() or not bundle.is_file():
        raise PacketMetadataError(f"missing or unsafe support bundle: {bundle}")
    try:
        raw = bundle.read_bytes()
        record = manifest.get("bundle")
        if (not isinstance(record, dict) or record.get("path") != bundle.name
                or hashlib.sha256(raw).hexdigest() != record.get("sha256")):
            raise PacketMetadataError(f"bundle checksum mismatch: {bundle}")
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as archive:
            return _checked_members(archive, manifest.get("files"))
    except (tarfile.TarError, OSError, EOFError) as exc:
        raise PacketMetadataError(f"unreadable support bundle {bundle}: {exc}") from exc


def _checked_members(archive: tarfile.TarFile, files) -> dict[str, bytes]:
    # Normalize historical Windows inventory keys. Tar names are always POSIX.
    if not isinstance(files, list):
        raise PacketMetadataError("missing bundle member inventory")
    expected = {}
    for entry in files:
        name = recorded_rel(entry.get("path")) if isinstance(entry, dict) else None
        if not isinstance(name, str) or name in expected:
            raise PacketMetadataError("invalid or duplicate bundle member record")
        expected[name] = entry.get("sha256")
    members = {}
    for member in archive:
        path = PurePosixPath(member.name)
        if (not member.isfile() or path.is_absolute() or ".." in path.parts
                or member.name in members or member.name not in expected):
            raise PacketMetadataError(f"unsafe or unexpected archive member: {member.name}")
        stream = archive.extractfile(member)
        if stream is None:
            raise PacketMetadataError(f"unreadable archive member: {member.name}")
        with stream:
            data = stream.read()
        if hashlib.sha256(data).hexdigest() != expected[member.name]:
            raise PacketMetadataError(f"bundled file checksum mismatch: {member.name}")
        members[member.name] = data
    if members.keys() != expected.keys():
        raise PacketMetadataError("bundle member inventory mismatch")
    return members


def _packaged_transition(change_dir: Path, outer: dict) -> tuple[dict, dict[str, bytes]]:
    """Verify the public inventory and bind the bundled transition to its receipt."""
    members = verified_bundle_members(change_dir, outer)
    try:
        inner = json.loads(members["manifest.yaml"].decode("utf-8"))
    except (KeyError, ValueError, RecursionError) as exc:
        raise PacketMetadataError("missing or invalid packaged transition manifest") from exc
    fields = ("format_version", "change_id", "origin", "origin_path",
              "source_revision", "transitioned_at", "notebook_workspace")
    if (not isinstance(inner, dict) or inner.get("format_version") != 1
            or any(inner.get(key) != outer.get(key) for key in fields)):
        raise PacketMetadataError("packaged transition manifest disagrees with receipt")
    return inner, members


def _snapshot_bytes(change_dir: Path, key: str, members: dict[str, bytes] | None) -> bytes:
    if members is not None:
        if key not in members:
            raise PacketMetadataError(f"Missing bundled staging snapshot {key}")
        return members[key]
    snapshot = change_dir / "supporting-docs" / key
    if (any(parent.is_symlink() for parent in snapshot.parents
            if parent.is_relative_to(change_dir))
            or snapshot.is_symlink() or not snapshot.is_file()):
        raise PacketMetadataError(f"Invalid staging snapshot for {key}")
    return snapshot.read_bytes()


def _snapshot_text(change_dir: Path, topic: str, entry: dict,
                   members: dict[str, bytes] | None) -> str:
    """Bind original bytes to the staging path and digest before reading headers."""
    name = recorded_rel(entry.get("path")) if isinstance(entry, dict) else None
    if (not isinstance(name, str) or Path(name).anchor or "\x00" in name
            or any(part in ("", ".", "..") for part in name.split("/"))
            or recorded_rel(entry.get("source_path")) != f"{topic}/{name}"
            or recorded_rel(entry.get("source_snapshot_path")) != f"source-snapshots/{name}"):
        raise PacketMetadataError(f"Inconsistent staging snapshot path for {name}")
    try:
        data = _snapshot_bytes(change_dir, f"source-snapshots/{name}", members)
        if hashlib.sha256(data).hexdigest() != entry.get("source_sha256"):
            raise PacketMetadataError(f"Staging snapshot checksum mismatch for {name}")
        # Every snapshot proves a move, but only root-level Markdown could
        # declare a staging ID in the original topic.
        return data.decode("utf-8") if "/" not in name and name.endswith(".md") else ""
    except (OSError, UnicodeError) as exc:
        raise PacketMetadataError(f"Unreadable staging snapshot {name}: {exc}") from exc


def _partial_staging_docs(change_dir: Path, manifest: dict | None, origin: dict,
                          members: dict[str, bytes] | None) -> Iterator[str]:
    """Read only snapshots of the same topic, bound to its recorded transition."""
    if not isinstance(manifest, dict) or manifest.get("format_version") != 1:
        return
    recorded = manifest.get("origin")
    if not isinstance(recorded, dict) or any(
            recorded.get(key) != origin.get(key) for key in ("kind", "id", "path")):
        return
    topic = recorded_rel(origin["path"])
    remaining = manifest.get("remaining_paths")
    entries = manifest.get("files")
    if (not isinstance(topic, str) or recorded_rel(manifest.get("origin_path")) != topic
            or not isinstance(remaining, list) or not remaining
            or not all(isinstance(path, str) and recorded_rel(path).startswith(topic + "/")
                       for path in remaining)
            or not isinstance(entries, list)):
        return
    for entry in entries:
        yield _snapshot_text(change_dir, topic, entry, members)


def has_packaged_support(change_dir: Path) -> bool:
    """Either half of an active package requires the complete receipt and bundle."""
    return any((change_dir / name).exists() or (change_dir / name).is_symlink()
               for name in ("supporting-docs.manifest.yaml", "supporting-docs.tar.gz"))


def verified_staging_id(folder: Path, change_dir: Path, manifest: dict | None,
                        origin: dict) -> str | None:
    """Replay a partial move from verified evidence, independent of checkout name."""
    members = None
    if has_packaged_support(change_dir):
        if (not manifest or (change_dir / "supporting-docs").exists()
                or (change_dir / "supporting-docs.manifest.yaml").is_symlink()):
            raise PacketMetadataError("Missing or ambiguous packaged transition manifest")
        manifest, members = _packaged_transition(change_dir, manifest)
    moved = _partial_staging_docs(change_dir, manifest, origin, members)
    first = next(moved, None)
    if first is None:
        return staging_header_id(folder)
    header = staging_header_id(folder, moved_docs=chain((first,), moved))
    # Only the transition can attest that the original topic had no header.
    # Missing evidence is never permission to synthesize a new declaration.
    repository = manifest.get("headerless_staging_repository") if manifest else None
    if header is None and isinstance(repository, str):
        return f"{repository}:staging:{folder.name}"
    return header


def _live_staging_docs(folder: Path) -> Iterator[str]:
    for doc in folder.glob("*.md"):
        try:
            yield doc.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise PacketMetadataError(f"Unreadable staging document {doc.name}: {exc}") from exc


def _header_values(text: str) -> Iterator[str]:
    fence = None
    for line, _ in split_keepends(text):
        fence = _fence_state(line, fence)
        if fence is None and line.startswith(_STAGING_HEADER):
            yield line[len(_STAGING_HEADER):].strip()


def staging_header_id(folder: Path, *, moved_docs: Iterable[str] = ()) -> str | None:
    """Resolve real declarations and fragments across the original topic."""
    declarations = set()
    fragments = set()
    for text in chain(_live_staging_docs(folder), moved_docs):
        for raw in _header_values(text):
            fragment = _FRAGMENT.fullmatch(raw)
            if fragment:
                fragments.add(_header_value(fragment[1]))
            else:
                declarations.add(_header_value(raw))
    if len(declarations) > 1 or (fragments and fragments != declarations):
        raise PacketMetadataError("Conflicting or unconfirmed staging IDs")
    # A malformed or blank declaration must fail validation. Only absence
    # permits the transition to derive an ID from the directory name.
    return next(iter(declarations), None)

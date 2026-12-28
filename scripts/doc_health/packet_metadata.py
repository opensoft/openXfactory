"""Shared read boundary for OpenSpec change metadata, never support manifests."""

from pathlib import Path
import re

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
    for key in ("origin", "related"):
        alternate = "x-" + key
        if alternate in packet:
            if key in packet:
                raise PacketMetadataError(f"both {key} and {alternate} were declared")
            packet[key] = packet.pop(alternate)
    if "origin" in packet and not isinstance(packet["origin"], dict):
        raise PacketMetadataError("origin must be a mapping")
    return packet


STAGED_ID_RE = re.compile(r"^[A-Za-z0-9_.-]+:staging:[a-z0-9][a-z0-9-]*$")
_STAGING_HEADER = re.compile(r"^Staging ID:([^\r\n]*)", re.M)
_FRAGMENT = re.compile(r"(.+?)[ \t]+\(fragment [1-9][0-9]*\)")


def _header_value(text: str) -> str:
    value = text.strip()
    if len(value) >= 2 and value.startswith("`") and value.endswith("`"):
        return value[1:-1]
    return value


def staging_header_id(folder: Path) -> str | None:
    """Resolve the topic's canonical header and check any fragment references."""
    declarations = set()
    fragments = set()
    for doc in folder.glob("*.md"):
        try:
            text = doc.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise PacketMetadataError(f"Unreadable staging document {doc.name}: {exc}") from exc
        for match in _STAGING_HEADER.finditer(text):
            raw = match[1].strip()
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

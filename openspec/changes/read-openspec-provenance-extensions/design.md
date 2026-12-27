# Design

## Context

Proposal support reads active packets, historical Git blobs and the approval block itself. Document health separately reads active and archived records. The archive gate must compare text even when the normalized values are identical.

## Goals and non-goals

Share one read boundary. Keep the active CLI, legacy writer output, bundle schema and original approval bytes intact. No metadata conversion or new exemption is authorized.

## Decisions

Use the repository strict YAML parser. Reject conflicting field spellings before resolving either. Normalize only the two top-level fields in memory. Keep the archived field name and lines for the existing comparison. Stop on unreadable provenance before appending or packaging. Other documents keep their own parsers.

## Risks and rollback

A prior parser may disregard extension fields. Exercise historical packets and both field forms through real validation and archive code. Deploy readers before any writer. Reverting these isolated reader changes remains possible while writers still emit the original spelling.

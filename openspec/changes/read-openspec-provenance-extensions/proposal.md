---
Status: draft
Authored: 2026-12-27
Kind: governance
code_surface: openxFactory (proposal verification, archive retention, document health and tests)
target_release: implemented (local feature 052 pending review, no release or pin change)
---
# Read provenance extensions before migrating writers

## Why

The candidate CLI rejects legacy metadata names in strict mode. Existing factory readers miss the corresponding extension keys on all 128 projected changes. No ratified declaration can be silently renamed to fix that.

## What Changes

Accept a single spelling for each provenance field at the packet boundary. Refuse ambiguous declarations. Preserve original text for archive comparison and keep creation, manifests and pin selection unchanged.

## Capabilities

### Modified Capabilities

- `release-realization` covers archive retention and read compatibility for packet metadata.

## Impact

Feature 052 covers the shared readers. Domain rollout, writer changes, corpus edits, CLI migration and release require separate review. Historical approvals retain their original scope.

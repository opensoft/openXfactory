---
sequenced_after:
  - commission-connectivity-installer-production
  - qualify-private-headscale-without-sonarcloud
---

# Pin the installer's RFC 3339 validator

Status: draft

## Why

The byte-identical contract-v4.4 validator refuses to validate bindings without its RFC 3339 format checker. A disposable Python environment using the installer's declared CI dependencies reproduced the refusal.

## What Changes

- Add rfc3339-validator 0.1.4 to the installer's existing source-validation requirements.
- Accept that one additional T024 file in the installer owner scope and refresh the Feature 043 definition under the affected installer and evidence owners.
- Retest the released validator and the installer suite with the complete declared dependency set.

## Capabilities

No capability changes. This supplies the runtime dependency of an existing published validation requirement.

## Impact

The installer dependency file, T024 owner scope and matching coordinator definition are affected. Release packaging and rollout decisions retain their existing gates.

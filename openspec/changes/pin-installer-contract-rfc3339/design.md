# Design for the installer's RFC 3339 dependency

Status: draft

## Context

The installer already runs its source suite after installing src/private_connectivity/requirements.txt. That file pins jsonschema 4.25.1. The separate RFC 3339 module is absent in a clean environment created using that exact declaration. The published contract-v4.4 validator detects the missing checker and refuses bound selections.

In a disposable local environment, adding the coordinator's hash-verified rfc3339-validator 0.1.4 and its existing locked dependency resolved the refusal. All 60 installer tests passed with the byte-identical released validator.

## Decision

Add the single direct line rfc3339-validator==0.1.4 to opensoft/xFactory-Installer src/private_connectivity/requirements.txt. Consume it through the existing validation workflow. Keep the released schema and validator byte-identical, with their original release digests. The existing T026 offline distribution lock remains the authority for the supported package build.

Only that dependency path is added to T024. After installer and evidence owner acceptance, update the T024 file field, matching owner scope, governing task-evidence record and frozen definition in openXfactory. Limit verifier or regression updates to the approved definition refresh and preserving the already authenticated predecessor readers, controls and receipts. Preserve task identity, cases, dependencies, command, custody and rollout gates. The definition cannot select an unreviewed successor manifest or authenticate new outputs.

## Validation

Recreate a clean environment using the revised installer requirements. Confirm the released validator refuses an invalid RFC 3339 timestamp and accepts a legitimately authorized fixture. Run the complete existing source suite and verify both vendored release digests. Protected CI needs its existing execution authority and exact-head independently accepted outputs before T024 admission.

## Rollout boundary

This dependency supplies source validation. T025 migration, T026 publication, target operations, installation, enrollment and Q1–Q5 require their existing prerequisites and approvals.

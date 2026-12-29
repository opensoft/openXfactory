## Why

Portfolio can dispatch the LedgerLinc QA preflight and browser invoice check, but both operations bind to Brett's pilot runner and Engineer002. Opensoft has assigned its existing dedicated Omni001 Cloud PC to Omni001@opensoft.one. The LedgerLinc operations need a governed target for that Windows and Edge identity.

## What Changes

- Bind the two LedgerLinc QA operations to the enrolled Omni001 artifact runner and verify that runner independently before dispatch and receipt acceptance.
- Use the approved Omni001 Windows and Edge session on the verified device and check its LedgerLinc and Business Central identities before any fixture is issued.
- Preserve Portfolio as the sole dispatcher, the one-fixture limit, and the existing draft, PDF hash and Client 02 controls.

## Capabilities

### New Capabilities

- `ledgerlinc-qa-managed-cpc-target` — Bind the existing LedgerLinc browser operations to one enrolled managed device and its approved QA identity.

### Modified Capabilities

## Impact

The published clearing register, xFactory consumer, managed OmniWorker package, and scoped Opensoft QA access must agree on the new enrollment. The scope is the existing Omni001 Cloud PC and the isolated LedgerLinc QA browser lane.

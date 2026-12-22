# Feature 050 · Clarifications carried into the specification

Status: record
Recorded: 2026-12-21 UTC

These answers derive from the [approved decision](../../openspec/changes/standardize-headless-api-first-factories/review/ratification.md)
and [review disposition](../../openspec/changes/standardize-headless-api-first-factories/review/decision-request.md).
No new owner decisions were needed for planning.

| Question | Answer applied |
| --- | --- |
| Can any client carry a human decision? | Yes, with separately verified human authority for the exact intent. A channel or delegated identity is insufficient. FR-002–003. |
| Does generation fencing alone permit resend? | No. Require covering deduplication or fence then prove complete prior non-acceptance. Otherwise suspend. A restore also requires independent history. FR-005–006. |
| What does the upstream feature deliver for the three pilots? | Inventory and report contracts, acceptance checks, synthetic cases and owner briefs. Each domain owns its implementation and evidence. FR-014, FR-016–019. |
| Can fixture success close the medical pilot? | Only within the owner-approved synthetic scope. Other environments stay unverified. No operational waiver transfers to another pilot. FR-014, FR-019. |
| When does a profile enter the bundle? | After a provisional landing, three reports, reviewed dispositions and final-digest qualification, subject to separate release gates. FR-013, FR-015 and FR-020. |
| Does Phase 8 authorize compulsory adoption? | No. It exercises the blocking rules and records a separate decision or deferral. A full warning minor and a separately approved breaking release must precede enforcement. FR-020. |

Provider-specific guarantees, rollback artifacts, cadence windows, operating deadlines and
approvers for each pilot must be supplied with evidence by its owner. Their absence blocks
that scope. A default value in the reference package cannot fill a gap.

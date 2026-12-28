# Design: a replaceable approval service

Status: draft

## Context

Hermes is our own service. It holds policy, checks requests and records decisions. It runs
no AI model. The [record rules](../../specs/hermes-governed-record-integrity/spec.md) already
make its approvals permanent and tie each one to an exact target, policy and reviewer.

## Goals / Non-Goals

**Goals**

- Replace the approval service without changing callers, policies or past records.
- Never have two services in charge, or none that callers wrongly believe is in charge.
- Ask a person for one decision per change of service.

**Non-Goals**

- Choosing a replacement for Hermes.
- Renaming released contracts.
- Switching to another product automatically when Hermes is down.
- Changing who may approve what.

## Decisions

### 1. The adapter is a contract, not another server

Each approval service ships a small translator that offers the shared operations. The
active service's address is configuration. There is no extra server in the middle that
could fail or be attacked.

The translator holds no policy, approvals or keys of its own. It never turns an error into
an approval.

| Operation group | What callers can do |
| --- | --- |
| Jobs | Submit, claim once, read status and record one outcome |
| Approvals | Request, read, decide and withdraw |
| Reviews | Ask for a review, register a reviewer's key and return an opinion |
| Policy | Read the policy in force and its digest |
| Records | Save and read evidence and its history |
| Status | Read which service is active and whether it is ready |

**Alternative: a proxy in front of every service.** Callers would never see an address
change, but every approval would depend on one more running part.

### 2. Every answer names the active service and its term

A **term** is a number that goes up by one each time a service takes over. Callers keep the
highest term they have seen and refuse a decision with a lower one. An old service that is
still running, or restored from a backup, cannot approve work.

The term is part of the answer, not the saved record. The published record formats do not
change. A separate history lists each term, its service and its start and end.

### 3. The records belong to xMind

The active service can export everything at any time as one **record package**:

- every published record, unchanged
- the history of terms
- a list of all files with counts and digests
- policies, by exact version and digest

It holds no keys, passwords or tokens. A new service gets its own. Copying a record does not
make it an active approval. The new service checks each one against its policy, grant and any
withdrawal, and keeps the rest as history.

### 4. How one service replaces another

```mermaid
flowchart TB
    accTitle: Replacing the approval service
    accDescr: A candidate passes the shared tests and runs a trial that does not count. The owner approves the change. New work pauses, records are exported and checked, the old service is stopped, late withdrawals are moved and the new one starts. If a check fails before the start, the old service resumes.
    tests["1. Shared tests"]
    trial["2. Trial<br/>Decisions do not count"]
    owner["3. Owner approves"]
    pause["4. Pause new work<br/>Withdrawals still work"]
    move["5. Export and import"]
    check["6. Compare every record"]
    stop["7. Stop the old service<br/>Move late withdrawals"]
    start["8. Start the new one<br/>Term goes up"]
    back["Old service resumes"]
    tests --> trial --> owner --> pause --> move --> check
    check -->|All match| stop --> start
    check -->|Any difference| back
```

- **Steps 4 to 8 run by themselves.** They have a time limit. If it passes before step 7,
  the old service resumes and the owner is told.
- **Withdrawals keep working** until the old service stops in step 7. Any that arrive after
  the export are moved and checked before step 8. Between steps 7 and 8 no service answers,
  so nothing can be approved.
- **Open work is not guessed at.** A job that may still be running stays held under its
  existing claim. An undecided request moves as undecided.
- **A failure between steps 7 and 8** also leaves nothing approved. The run tries step 8
  again. If that fails, it starts the old service with a new term and tells the owner.

### 5. Going back

Before the new service records anything, the old one can resume with a new term. After that,
going back is another change of service and moves the newer records too. The old copy is
never simply switched on again, because it would be missing decisions and withdrawals.

### 6. What a person does

| Task | How often |
| --- | --- |
| Approve a change of service | Once per change |
| Look at an alert | Only when a change stops or a check fails |

Tests, trials, exports and comparisons need nobody. An export is also made and checked on a
schedule, so a problem shows up long before a change is needed.

## Risks / Trade-offs

- **Work pauses during a change.** The trial measures how long the export takes, so the
  pause can be planned.
- **A trial cannot show everything.** It compares decisions on real requests, but rare cases
  come only from the shared tests.
- **The shared operations could copy Hermes too closely.** Build a second, simple test
  service early. If it needs a Hermes detail, the contract is wrong.
- **Old names remain.** Readers will see "Hermes" in contracts for some time.

## Migration Plan

1. Publish the shared operations and tests.
2. Add the Hermes adapter. Its current API keeps working.
3. Prove the contract with a small test service that decides nothing real.
4. Move callers one at a time.
5. Give Hermes's private records a shared format, then check scheduled exports.
6. Rehearse a change to the test service and back, on test data.
7. Retire direct use of Hermes's API after every caller has moved.

## Open Questions

1. **How long may new approvals pause during a change?** The rehearsal gives a measured
   time. The owner sets the limit when approving a change.

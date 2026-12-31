# Design: what a shared client needs from the API shape

Status: ratified
Ratified by: extend-headless-api-shape

## Context

The [ratified design](../define-headless-api-shape/design.md) fixes the common routes, records and codes. This one adds to it. Where the two differ, this one decides once it is ratified:

- It replaces the table of what happens when an approval is refused or withdrawn.
- It extends the rows for `GET /contract`, `GET /me` and `GET /operations`, and the rule about waiting.
- It adds two exceptions to the rules for base codes: how long a client keeps its key after a lost reply, and what a busy reply may tell.

## Decisions

### 1. The contract names shared catalogues

A shared catalogue is a set of collections and actions that several factories serve in the same way. The contract lists each with its version and parts:

```yaml
catalogues:
  - name: sample-catalogue
    version: 1
    parts: [records, reviews]
```

A client offers only what is listed. A factory without one gives an empty list.

### 2. A purpose for private records

A person may see a patient's records for billing and not for treatment.

| Question | Answer |
| --- | --- |
| Where does a request name its purpose? | In the `Factory-Purpose` header, such as `treatment`. The place is the same for reads, eligibility and commands. |
| How does a client know that it needs one? | The contract says so for each collection and action. |
| How does it know which ones the caller may use? | `/me` lists what their grants allow for each tenant. It never says for whose records, or whether anyone has consented. |
| What if it is missing? | `invalid_request`, before the target is looked up. The reply is the same for every target. |
| What if it isn't allowed for this record? | The same reply as for a record that doesn't exist. Lists leave it out. |

Like the `Factory-Tenant` header, it only selects from what the caller already has. The purpose becomes part of a command's intent, so an operation and its decisions are shown only to people for whom that purpose is allowed.

**When a consent ends,** people who relied on it no longer see the work. If its outcome is still uncertain, somebody has to be able to close it, or it holds its resource for ever. So the domain names somebody for this case, for example a safety officer. That person may see and close the operation without the consent, and sees nothing else about the record.

*Not chosen:* the purpose in the address, because addresses end up in logs and browser history. Also not in the body, because reads have none.

### 3. Finding one's own work

`GET /operations?key=` returns only what the caller submitted with that key, in the same tenant and as the same person or program. Someone else's key gives the same empty list as an unused one.

- A key may appear in an address, so it must reveal nothing private.
- The standard ties a key to an action and a target, so one key can find more than one operation. Each record shows which is which.
- An empty list doesn't prove that a request was lost, because it may still be on its way. Sending it again with the same key is safe.
- After a lost reply, a client keeps its key until it knows the outcome of that command, whatever the code table says. Only `not_found` on a retry with the same tenant and purpose ends that. The client then stops, and doesn't send the command under a new key by itself.

### 4. Withdrawal and standing policies

This table replaces the one in the ratified design:

| Event | Result |
| --- | --- |
| Approval refused | `cancelled`, `approval_refused` |
| Approval withdrawn before the operation ended, and nothing was sent yet | `cancelled`, `approval_withdrawn` |
| Approval withdrawn before the operation ended, and something may have been sent | Nothing more is sent. The operation is `suspended` until its outcome is proven or closed. |
| Approval withdrawn after the operation ended | The operation keeps its state. The decision shows the withdrawal, and nothing further that rests on the approval is sent. |
| Approval given by a standing policy | Recorded as a past decision that names the policy and its version. A person whom the domain names can withdraw it. |

Example: a plan was approved and started a week ago. A clinician withdraws the approval. None of its next steps is sent, and the record still shows that it was started properly.

A standing policy is approved by a person in advance, for named kinds of work, within limits and until an end date. Ordinary access rules are not one.

### 5. Waiting times

Any reply to a read may carry `Retry-After`, for example a list in which an answer is expected. Whether it does must not reveal hidden work.

### 6. It stays version 1

Two rules change their meaning. Until now, a withdrawal after the work had ended would have made it `suspended`, and a client took a new key after every `invalid_request`. The ratified design asks for a new major version when a meaning changes. This stays version 1 only because no record format or check has been released from it, and no factory is known to serve it. The [ratified tasks](../define-headless-api-shape/tasks.md) say that it isn't final before a real factory passes the check.

## A limit that remains

A caller may see a record while hidden work holds it. A command then gets `resource_busy`. As the ratified design says, the reply doesn't tell who or what holds the record. But the caller still learns that something is going on. The spec now says so openly. Hiding it would mean accepting a command that can't run, and the ratified rule says that such a command gets `resource_busy`.

## Risks

| Risk | Answer |
| --- | --- |
| The build of the shape starts without these rules | Decide this change first, or tell that feature to leave room for them |
| Purposes make simple factories harder to build | A factory without private records ignores the header and lists no purposes |
| A client shows something under the wrong purpose | The purpose only selects. The grant and the consent still decide. |

## Owner decisions

Brett Heap accepted all four recommendations on 30 December 2026 ([record](review/ratification.md)).

1. **Approve this exact text as part of version 1,** although it changes two meanings? Recommended.
2. **Does the feature that builds the shape include it from the start?** Recommended, because it affects the record formats and routes that are built first.
3. **Accept that a busy reply hints at hidden work?** Recommended. The reply names nobody.
4. **Must a domain with private records always name somebody who can close uncertain work after a consent ends?** Recommended, because the work would otherwise hold its resource for ever. The cost is that this person sees one operation about a patient who withdrew consent. This rule came from the review of the draft, after the owner had chosen the other points.

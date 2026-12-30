# Design: one API shape for headless factories

Status: ratified
Ratified by: define-headless-api-shape

## Context

The [ratified standard](../standardize-headless-api-first-factories/design.md) defines ten roles, such as `discover`, `command` and `status`, and lets each domain choose the routes. This design fixes the routes, records and codes for those roles. The standard's rules for permissions, retries and recovery still apply in full. Where this design says less, the standard decides.

## Goals

- One client can do the common work in any factory, without code for that domain.
- A domain can add what it needs without changing what the common parts mean.
- An existing factory can adopt the shape step by step.

**Not included:** a shared service, database or UI, common domain data, mandatory adoption, and any deployment.

## Decisions

### 1. Common routes

Each factory serves the shape under one base path of its own choice, such as `/api/v1`. The shape has its own version, given in the contract, so a factory whose v1 is already in use can serve shape 1 at `/api/v2`.

| Route under the base path | Purpose | Role in the standard |
| --- | --- | --- |
| `GET /contract` | OpenAPI document, shape version, actions and domain codes | (new) |
| `GET /readiness` | Which kinds of work are ready | (new) |
| `GET /me` | Verified actor, client, and grants for each tenant | `discover` |
| `GET /capabilities` | Actions the caller may use, and their possible targets | `discover` |
| `GET /capabilities/{action}?target=` | Whether this action is possible now, and the current revision | `eligibility` |
| `GET /{collection}`, `GET /{collection}/{id}` | The domain's own records | `list` |
| `POST /operations` | Request an action | `command` |
| `POST /operations/{id}/cancellation` | Stop it if nothing was sent yet | `command` |
| `GET /operations` | Recent and unfinished work the caller may see | `operations` |
| `GET /operations/{id}` | State and result | `status` |
| `GET /operations/{id}/evidence` | References to verified evidence | `evidence` |
| `GET /decisions`, `GET /decisions/{id}` | Decisions waiting for a person, and past ones | `decisions` |
| `POST /decisions/{id}` | A person picks one of the offered options | `approve` |
| `POST /decisions/{id}/revocation` | A person withdraws an approval | `revoke` |

`GET /healthz` sits outside the base path and says only that the process runs. Hermes may serve the decision routes. The contract then gives their address.

**One route for all commands.** The body names the action, target, revision and input, and the `Idempotency-Key` header carries the retry key. The OpenAPI document gives each action its own input schema. A route per action reads well, but every client then has to learn each domain's routes. A domain can keep such routes as adapters.

**A read-only factory** serves every `GET` route. Its operations and decisions are empty lists. It lists no actions and answers `unsupported` to every `POST`.

**Rules for all replies**

- **Lists** take `limit` and `cursor` and return `items` and `next`. An empty `next` means the end. Lists show only what the caller may see.
- **Tenants:** `/me` lists the caller's tenants. A caller with more than one names it in the `Factory-Tenant` header. The header only selects. The grant still decides.
- **Waiting:** an unfinished operation, `rate_limited` and `unavailable` carry `Retry-After`.
- **The contract** is the same for every signed-in caller and names no tenant or record.

### 2. One operation record

```json
{
  "id": "op-a",
  "action": "sample.run",
  "target": "item-a",
  "revision": "r7",
  "state": "suspended",
  "ended": false,
  "reason": {"code": "outcome_unknown", "domainCode": "sample.observer_missing"},
  "receipts": [], "evidence": [], "cleanup": [],
  "correlationId": "request-a",
  "updatedAt": "2026-12-30T12:00:00Z"
}
```

| State | Ended | Meaning |
| --- | --- | --- |
| `accepted` | No | Saved, and will survive a restart |
| `waiting` | No | Needs a person's approval |
| `running` | No | A worker owns it and it is progressing normally |
| `suspended` | No | The outcome is uncertain. Nothing is sent again without proof. |
| `succeeded` | Yes | Result and cleanup are verified |
| `failed` | Yes | Failure is proven and cleanup is verified, or it was refused before anything was sent |
| `cancelled` | Yes | A person or the caller stopped it before anything was sent |
| `closed` | Yes | A person ended work that nobody could prove. Never a success. |

The states are fixed. `reason` explains them, with its own base list, because error codes describe a refused request and not the result of work:

| Base reason | Used with |
| --- | --- |
| `approval_needed` | `waiting` |
| `outcome_unknown`, `cleanup_unproven` | `suspended` |
| `work_failed`, `refused` | `failed` |
| `cancel_requested`, `approval_refused`, `approval_withdrawn` | `cancelled` |
| `closed_by_person` | `closed` |

One failed or empty lookup doesn't make work uncertain for good, and a provider's "failed" isn't final while cleanup is unproven.

An unfinished operation blocks only commands that need the same exclusive resource. Those get `resource_busy`. An ended one blocks nothing.

### 3. Decisions by a person

A decision record holds the operation, the fingerprint of its exact intent, the revision, the situation, the evidence, at most three options, one recommendation, and what happens with each option and with no answer. This is the standard's rule for parked decisions.

An answer repeats the fingerprint and revision. If either has changed, the reply is `revision_conflict`. The same person sending the same answer again gets the recorded decision. A different answer gets `idempotency_conflict`.

| Event | Result |
| --- | --- |
| Approval refused | `cancelled`, `approval_refused` |
| Approval withdrawn before anything was sent | `cancelled`, `approval_withdrawn` |
| Approval withdrawn later | Nothing more is sent. The operation is `suspended` until its outcome is proven or closed. |

**Closing uncertain work is the riskiest decision,** because it frees the resource. It is refused unless all of these hold:

- The person has the role that the domain names for it.
- No worker holds the work, and a late worker can no longer change it or send anything.
- The provider can't prove the outcome.
- A fresh, independent reading shows that nothing is still running.

The record keeps who, when, why and the evidence reference. A domain may keep closing off its API and offer it only to operators on the host. The decision is then listed without that option.

### 4. Base codes with domain extensions

Every error reply has the same form:

```json
{
  "code": "resource_busy",
  "domainCode": "sample.bench_held",
  "message": "The bench is in use.",
  "correlationId": "request-a"
}
```

`code` is always a base code. `domainCode` is optional.

| Base code | HTTP | The client should | Key | Outcome class |
| --- | --- | --- | --- | --- |
| `invalid_request` | 400 | Correct the request | New | `deny` |
| `unauthenticated` | 401 | Sign in again | Same | `deny` |
| `denied` | 403 | Stop | None | `deny` |
| `not_found` | 404 | Stop. It may be missing or hidden. | None | `missing` |
| `unsupported` | 405 | Stop. This factory doesn't offer it. | None | `deny` |
| `revision_conflict` | 409 | Read again, then decide | New | `stale` |
| `resource_busy` | 409 | Try later | Same | `busy` |
| `idempotency_conflict` | 409 | Stop. The key belongs to other work. | None | `conflict` |
| `expired` | 410 | Read the old operation. Don't resend. | None | `expired` |
| `too_large` | 413 | Send less | New | `deny` |
| `rate_limited` | 429 | Wait as long as `Retry-After` says | Same | `busy` |
| `unavailable` | 503 | Wait as long as `Retry-After` says | Same | `unavailable` |

A successful reply maps to `ok`, and one with an unfinished operation to `pending`. `expired` includes `operationId` when the caller may see that operation.

A domain adds codes in its contract document:

```yaml
domain_codes:
  sample.bench_held:
    extends: resource_busy
    meaning: Another run holds this bench.
```

- The part before the first dot is the domain, so two domains can't clash.
- The base code alone decides the HTTP status and what the client does. A domain code only adds detail. If a situation needs different behavior, it needs a different base code.
- Reasons are extended in the same way.
- `not_found` and `unauthenticated` can't be extended, because extra detail could reveal hidden records. For the same reason, a busy reply says who or what holds the resource only if the caller may see it.
- If several domains need the same code, a later version can add it to the base set. A client that meets an unknown base code goes by its HTTP status and doesn't resend a command.

*Not chosen:* domain codes in the `code` field. Every client would then need every domain's list.

### 5. One layout

| Part | Does | Never does |
| --- | --- | --- |
| API | Checks identity and input, calls the services | Start timers or work on a read |
| Application services | Make every decision | Depend on a transport or UI |
| Worker | Owns and carries out accepted work | Decide by itself what is allowed |
| Client | Shows and requests | Reach a store, provider or worker |

Each part can be built, released and rolled back on its own.

### 6. Reusable evidence

A passing result may be reused for a later revision if every build input is identical, the input list is complete, and both revisions passed their own checks. The checker, profile and environment must also be the same, nothing may be withdrawn, and the result may not be older than the limit in the approved scope. Otherwise the check runs again. This keeps the standard's rule that a changed profile needs new evidence.

### 7. Check a real factory

The shared check starts its own fixture, sends its own requests and counts effects. It accepts [no other inventory](../../../scripts/headless_profile/suite.py) today, and on purpose runs no code from a domain.

Testing a real factory changes that boundary. The domain's launcher has to run outside the check's own process, in a disposable environment with synthetic data, no credentials and no network except the check's test provider. The check still makes every request with fresh values, runs its deliberate-defect test, and gives the verdict itself. Anything it couldn't test blocks the pass.

The [declaration format](../../../scripts/headless_profile/data/declaration.schema.json) also needs a new edition. Today it can't express a path with an `{id}`, the contract and readiness routes, the shape version or domain codes. Edition 1 stays valid.

## What codeXfactory would have to change

| Gap in its v1 | Way forward |
| --- | --- |
| v1 is frozen and already uses `/api/v1` | Serve the shape under its next major version. Keep v1 as an adapter. |
| A route per action, and many commands return the changed record | Give each action a name and an operation. |
| Normal work in progress can show as `suspended` | Show it as `running`. Until then, `suspended` must not ask a person to act. |
| A closed run shows as `failed` | Show `closed` in the new version. |
| Closing is allowed only on the host | Keep it there. The shape permits that. |
| An expired key gives `idempotency_conflict` | Give `expired`. |

## Lessons and where they went

| Lesson | Where |
| --- | --- |
| A client shouldn't load a UI to find one action | `/me`, `/capabilities` |
| A page read must not start stored changes | Layout |
| Failed work must not block its resource | End states |
| Closing uncertain work needs proof that nothing runs | Decisions by a person |
| A provider's "failed" isn't final while cleanup is pending, and one empty lookup proves nothing | Operation record |
| Clients need codes, not text | Base codes |
| Unrelated merges shouldn't make evidence stale | Reusable evidence |
| No decision record means no effect, programs need their own identity and grant, and a job that is handed over must not run twice | Already in the ratified standard |

## Order of work

1. Write the contract document, record formats, base codes and examples. Test them on a read-only and a non-engineering example.
2. Add the new declaration edition. Let the check run against a second, independent fixture factory, then a real one.
3. Build openXfactory's control API to the shape, read-only routes first. It needs its own change.
4. Agree with codeXfactory how and when its next version closes the gaps above.
5. Offer the starter to the other domains. Each decides for itself.

Any step can stop without affecting existing routes, because adoption is opt-in.

## Risks

| Risk | Answer |
| --- | --- |
| The shape fits engineering best | Test it on a read-only and a non-engineering example before it is final |
| One command route hides large differences | Each action has its own input schema and permission |
| Domain codes grow without limit | Each one needs a base code, a meaning and a place in the contract |
| A launcher runs domain code near the check | Separate disposable environment, and the check trusts only what it observes |
| Another layer before anyone has adopted the first | It stays opt-in, and the shape isn't final until a real factory passes step 2 |

## Owner decisions

Brett Heap accepted all four recommendations on 30 December 2026 ([record](review/ratification.md)).

1. **One command route for every action?** Recommended. The alternative is a route per action.
2. **Is openXfactory's control API the first new build?** Recommended, with codeXfactory as the proof on real use.
3. **Do the eight states, nine reasons and twelve base codes fit?** Later versions can add codes and reasons. Changing a meaning needs a new major version.
4. **Start now, before any factory uses the profile?** Recommended. The shape and a check for real factories are what a first adopter needs. The paused work stays paused.

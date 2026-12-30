## Purpose

Give every adopting factory the same routes, records and codes, so that one client can work with any domain. The requirements of `factory-api-first`, `factory-headless-execution` and `factory-client-independence` continue to apply in full.

## ADDED Requirements

### Requirement: Common routes under one base path

A factory that adopts the API shape SHALL serve the shape's routes under one base path of its choice, and its contract SHALL state the shape version separately from the factory's own API version. Every adopting factory SHALL serve the contract, readiness, identity, capability, operation, evidence and decision read routes. The contract MAY name another authority that serves the decision routes. A read-only factory MUST list no actions and MUST refuse every submission as `unsupported`, before any other check of its content. Domain read routes MAY be added and MUST NOT reuse a common route for another meaning. Adoption SHALL be declared by the domain and MUST NOT be required by this capability.

#### Scenario: One client reads two domains

- **WHEN** a client that knows only the shape connects to two adopting factories with a valid identity for each
- **THEN** it reads its identity, capabilities, operations and readiness from both with the same requests and record formats
- **AND** it needs no code or configuration for either domain beyond address and sign-in

#### Scenario: A read-only factory receives a command

- **WHEN** an authorized reader submits a command to a read-only factory
- **THEN** the reply is `unsupported` and nothing changes
- **AND** its operation and decision lists are readable and empty

#### Scenario: A factory already uses version 1 for something else

- **WHEN** a factory with a published v1 serves the shape at the base path of its v2
- **THEN** the contract names shape version 1 and the published v1 keeps its behavior

#### Scenario: An existing route remains in use

- **WHEN** an adopting factory keeps an earlier route as a declared adapter
- **THEN** the same request through the adapter and the common route gives the same decision and the same operation

### Requirement: Common record formats

The shape SHALL publish closed formats for the identity, capability, readiness, contract, operation, evidence, decision, list and error records. Lists MUST be bounded and use a cursor. An unfinished operation and the errors `rate_limited` and `unavailable` MUST tell the client when to try again. The contract record MUST be the same for every signed-in caller and MUST NOT name a tenant or record. A caller with grants in several tenants SHALL name one for each request. The named tenant selects a grant and MUST NOT confer one.

#### Scenario: A list has more than one page

- **WHEN** a client follows the cursor of an operation list to its end
- **THEN** it receives each operation that it may see once, and no count or gap reveals a hidden one

#### Scenario: A caller with two tenants names none

- **WHEN** a caller with grants in two tenants sends a request for tenant data without naming one
- **THEN** the reply is `invalid_request` and shows no data of either

#### Scenario: A caller names a tenant without a grant

- **WHEN** a caller names a tenant for which it holds no grant
- **THEN** the reply is the same as for a tenant that doesn't exist

### Requirement: Commands use one route and one record

Every request for a domain action SHALL be submitted to the operations route with an action name, target, observed revision, input and `Idempotency-Key`. Cancellation and decisions by a person use their own common routes. The contract MUST publish an input schema and required permission for each action. The reply SHALL be the operation record, with 202 while the operation has not ended and 200 when it has. The record SHALL carry the action, target, revision, state, reason, correlation identifier and references to its receipts, evidence and cleanup. An equivalent retry MUST return the original operation and correlation identifier. The service MUST check that the caller may see the target before any other refusal.

#### Scenario: A reply is lost

- **WHEN** a client repeats a command with the same key after losing the reply
- **THEN** it receives the original operation in its current state and no second operation exists

#### Scenario: An action is not in the contract

- **WHEN** a client submits to a factory that accepts commands an action name that its contract doesn't list
- **THEN** the reply is `invalid_request` and no operation is created

#### Scenario: A command names a hidden target

- **WHEN** a caller submits a command for a target it may not see and for one that doesn't exist
- **THEN** both replies are `not_found`, even if other work holds the hidden target

#### Scenario: The caller cancels in time

- **WHEN** the submitting caller cancels an operation before anything was sent
- **THEN** the operation becomes `cancelled` and nothing is sent afterwards

#### Scenario: The caller cancels too late

- **WHEN** a caller cancels an operation after something may have been sent
- **THEN** the reply is the operation in its current state, and the cancellation changes nothing

### Requirement: Every operation can end

An operation SHALL have one of the states `accepted`, `waiting`, `running`, `suspended`, `succeeded`, `failed`, `cancelled` or `closed`. The last four are final. A domain MUST NOT add a state. Every `waiting`, `suspended`, `failed`, `cancelled` and `closed` operation SHALL carry a base reason. Work that progresses normally MUST show as `running` and not as `suspended`. A proven failure with verified cleanup MUST become `failed`. An uncertain outcome MUST stay `suspended` until it is proven or closed. An operation that has not ended MAY block only commands that need the same exclusive resource. An ended operation MUST NOT block any.

#### Scenario: Work fails with proven cleanup

- **WHEN** the provider's failure and the cleanup are both verified
- **THEN** the operation becomes `failed` with the reason `work_failed`
- **AND** the next command for the same exclusive resource is accepted

#### Scenario: Cleanup is not proven

- **WHEN** the provider reports a failure and cleanup can't be verified
- **THEN** the operation stays `suspended` and commands that need the same exclusive resource get `resource_busy`

#### Scenario: Another action doesn't need the held resource

- **WHEN** an operation on a target is suspended and a caller requests an action that doesn't need its exclusive resource
- **THEN** the suspended operation doesn't block it

### Requirement: Closing uncertain work needs safeguards

Only an authenticated person in the role that the domain names SHALL close a suspended operation. The service MUST refuse unless no worker holds the operation, earlier workers can no longer send or change its result, the outcome can't be proven, and a fresh independent reading shows that nothing is still running. A missing or old reading MUST count as still running. The record MUST keep the person, time, reason and evidence reference. `closed` MUST NOT be shown or counted as success. A domain MAY offer closing only outside its API, and MUST then list the pending decision without that option.

#### Scenario: A person closes work that nobody can prove

- **WHEN** a person in the named role closes a suspended operation and every safeguard holds
- **THEN** it becomes `closed` with the decision on its record, and the next command for its resource is accepted

#### Scenario: Work may still be running

- **WHEN** a worker holds the operation, or the independent reading is missing, old or shows activity
- **THEN** closing is refused and the resource stays held

#### Scenario: A stalled worker returns after closing

- **WHEN** a former worker resumes after the operation was closed
- **THEN** it can neither send anything nor change the outcome

#### Scenario: A machine tries to close uncertain work

- **WHEN** a machine or delegated identity answers the pending decision to close an operation
- **THEN** the reply is `denied` and the state doesn't change

### Requirement: Decisions are bound to exact work

A decision record SHALL name the operation, intent fingerprint and revision and follow the delivery rules of `roles-authority-model` for parked decisions. An answer MUST repeat the fingerprint and revision. The same answer from the same person MUST return the recorded decision, and a different one MUST be refused as `idempotency_conflict`. A refused approval, or one withdrawn before anything was sent, SHALL make the operation `cancelled`. After an approval is withdrawn later, nothing more MUST be sent, and the operation SHALL be `suspended` until its outcome is proven or it is closed.

#### Scenario: The work changed before the answer

- **WHEN** a person answers a decision with a fingerprint or revision that is no longer current
- **THEN** the reply is `revision_conflict` and the decision stays open

#### Scenario: The reply to an answer is lost

- **WHEN** the same person sends the same answer again
- **THEN** the reply is the recorded decision and nothing happens twice

#### Scenario: An approval is withdrawn after sending

- **WHEN** a person withdraws an approval after the work may have reached the provider
- **THEN** nothing more is sent and the operation is `suspended`, not `cancelled`

### Requirement: Base codes with domain extensions

Every error reply SHALL carry a `code` from the published base set, a safe message and a correlation identifier. Every operation reason SHALL carry a code from the separate base set of reasons. A domain MAY add a `domainCode` to either. Each domain code MUST start with the domain's name, and the contract MUST give its meaning and the one base code or reason that it extends. The base code alone SHALL decide the HTTP status, the client's next action and whether a key is reused. A domain code MUST NOT ask for different behavior. A domain MUST NOT change the meaning of a base code or put a domain code in the `code` field. `not_found` and `unauthenticated` MUST NOT carry a domain code, and no message or code may reveal work or records that the caller may not see.

#### Scenario: A client doesn't know a domain code

- **WHEN** a client receives `resource_busy` with a domain code it has never seen
- **THEN** it acts correctly on `resource_busy` alone

#### Scenario: A domain code has no base

- **WHEN** a contract lists a domain code without a base code or reason, or extends one outside the base sets
- **THEN** the check fails and names that code

#### Scenario: A reply contains an undeclared domain code

- **WHEN** a running factory returns a domain code that its contract doesn't list
- **THEN** the check fails and names the operation and code

#### Scenario: A hidden record is requested

- **WHEN** a caller asks for a hidden record and for one that doesn't exist
- **THEN** both replies are `not_found` with the same content except the correlation identifier

#### Scenario: An expired key is reused

- **WHEN** a client retries with an expired key and may still see the original operation
- **THEN** the reply is `expired` with that operation's identifier, and nothing new starts

#### Scenario: A client meets a newer base code

- **WHEN** a client receives a base code that it doesn't know
- **THEN** it goes by the HTTP status and doesn't resend a command

### Requirement: Separate parts with no work on a read

An adopting factory SHALL keep its API, application services, workers and clients separate, so that each API, worker and client can be released and rolled back alone. A read or a client start MUST NOT change domain records, start a timer or take ownership of work.

#### Scenario: Reads without a client

- **WHEN** a factory starts with no client installed and every read route is called
- **THEN** all replies are complete and the domain's records are unchanged

### Requirement: Evidence may be reused for identical builds

A passing check result SHALL name the revision, build inputs, checker, profile and environment that it tested. It MAY be reused for a later revision that descends from it only while the input list is complete, every input is identical in content and file mode, both revisions passed their own checks, the checker, profile and environment are unchanged, nothing used is withdrawn and the age limit of the approved scope has not passed. If any of these can't be shown, the check MUST run again.

#### Scenario: An unrelated document is merged

- **WHEN** a later revision changes no build input and every other condition holds
- **THEN** the earlier result may be reused for it

#### Scenario: One input changes

- **WHEN** a later revision changes the content or file mode of one build input
- **THEN** the earlier result can't be used

#### Scenario: The checker is corrected

- **WHEN** the checker or profile changes, or one of its digests is withdrawn
- **THEN** results from the earlier version can't be reused, even if the factory's build is identical

### Requirement: The shared check runs against a real factory

The shared check SHALL accept any adopting factory that supplies a reviewed declaration and a launcher for an isolated copy with synthetic data. The launcher MUST run outside the check's process in a disposable environment without credentials, and with no network except the check's test provider. The check MUST make its own requests with fresh unpredictable values, count effects at its own test provider, run its positive control and seeded defect, and reach its own verdict. It MUST refuse a managed target. It MUST test every common route, code, reason and state that applies to the declared scope. Any that it could not test MUST block the pass and be named. A pass on the check's own fixture MUST NOT count for a domain.

#### Scenario: A factory other than the fixture is checked

- **WHEN** an adopting factory starts its isolated copy and the check runs
- **THEN** the check tests that factory and reports a result for it

#### Scenario: One state could not be tested

- **WHEN** the check can't bring a factory that accepts commands into one of the applicable states
- **THEN** the result is blocked and names that state

#### Scenario: The launcher reports its own success

- **WHEN** a launcher supplies a verdict or recorded replies
- **THEN** the check ignores the verdict and fails the cases it couldn't observe itself

### Requirement: openXfactory uses the shape itself

The first version of openXfactory's control API SHALL adopt this shape. It MUST work with no UI installed and pass the same check as a domain. It MUST NOT give openXfactory access to a domain's records or decisions.

#### Scenario: The control API is first released

- **WHEN** openXfactory proposes its first control API release
- **THEN** a passing result of the shared check for that build is required

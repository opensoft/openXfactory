## Purpose

Add the rules that a shared client needs to the API shape: which shared set of operations a factory serves, private records, finding work again, and approval by a standing policy. The other requirements of `factory-api-shape` stay as they are.

## ADDED Requirements

### Requirement: The contract names shared catalogues

A **catalogue** is a published set of collections and actions that several factories can serve in the same way. The contract SHALL name each catalogue that the factory serves, with its version and the parts that it serves. A factory that serves none SHALL give an empty list. A catalogue's names MUST NOT be used for anything else, and a catalogue MUST NOT change a common route, record, state or code.

#### Scenario: A factory serves part of a catalogue

- **WHEN** a catalogue has five parts and a factory serves three of them
- **THEN** the contract names the catalogue, its version and those three parts, and a client offers nothing from the other two

### Requirement: A named purpose for private records

The contract SHALL state for each collection and action whether a request must name a purpose. Reads, eligibility and commands SHALL all name it in the `Factory-Purpose` header. The named purpose selects from the caller's own grants and consents and MUST NOT confer any. It is **covered** when those allow it for the record and for the subject that the request is about. A purpose on a request that needs none SHALL be ignored and not recorded.

A missing purpose MUST be refused as `invalid_request`. A purpose that isn't covered MUST give the same reply as a target that doesn't exist, and a list MUST leave out what it doesn't cover. The capability list SHALL leave out targets that need a purpose when the request names none. The identity record SHALL list, for each tenant, the purposes that the caller's grants allow. It MUST NOT say for whose records, or whether anyone has consented.

The purpose SHALL be part of a command's intent, and the operation and its decisions SHALL show it. The routes for operations, evidence and decisions need no purpose. They SHALL treat an operation or decision as missing, in a list and when it is read alone, when its purpose isn't covered for this caller, except for a person named to close it, as described next. A cancellation, an answer or a withdrawal SHALL use the purpose of its operation. A domain MUST name only people who may see a decision to answer it, to close its operation or to withdraw its approval.

When a consent ends, an operation that relied on it and has not ended MUST NOT be left without a person who may close it. The domain SHALL name at least one person in the closing role for this case. That person MAY see and close the operation without the consent, and this MUST NOT show them anything else about the record.

#### Scenario: A purpose is missing

- **WHEN** a caller names no purpose, once for a private record that it may see and once for one that is hidden
- **THEN** both replies are the same `invalid_request`, except for the correlation identifier

#### Scenario: A purpose is not covered

- **WHEN** a person who may see a patient's records for billing asks for them for treatment
- **THEN** the reply is the same as for a patient who doesn't exist
- **AND** the identity record shows that person that only billing is allowed

#### Scenario: Two patients ask the same team

- **WHEN** a clinician may see a team, treats one patient and lists the operations on that team
- **THEN** the operations about that patient are listed, and those about another patient are left out

#### Scenario: A consent ends while work is uncertain

- **WHEN** a patient's consent ends while an operation about that patient is `suspended`
- **THEN** people who relied on that consent no longer see the operation
- **AND** a person whom the domain named for this case can still see it, and can close it when the safeguards hold

#### Scenario: Eligibility is asked for a private record

- **WHEN** a client asks whether an action is possible on a private record and names no purpose
- **THEN** the reply is `invalid_request` and shows nothing about the record

#### Scenario: A factory has no private records

- **WHEN** a client names a purpose to a factory whose contract asks for none
- **THEN** the factory ignores it, and its identity record lists no purposes

## MODIFIED Requirements

### Requirement: Common record formats

The shape SHALL publish closed formats for the identity, capability, readiness, contract, operation, evidence, decision, list and error records. Lists MUST be bounded and use a cursor. An unfinished operation and the errors `rate_limited` and `unavailable` MUST tell the client when to try again. Any other reply to a read MAY do the same. A client MUST NOT ask again by itself before that time, except after a command of its own. Whether a reply gives a time, and which one, MUST NOT reveal anything that the caller may not see. The contract record MUST be the same for every signed-in caller and MUST NOT name a tenant or record. A caller with grants in several tenants SHALL name one for each request. The named tenant selects a grant and MUST NOT confer one.

**Modified over `define-headless-api-shape`'s addition by extend-headless-api-shape (2026-12-30):** — that ratified change adds this requirement and has not been archived. This block keeps its rules and adds waiting times on any read.

#### Scenario: A list has more than one page

- **WHEN** a client follows the cursor of an operation list to its end
- **THEN** it receives each operation that it may see once, and no count or gap reveals a hidden one

#### Scenario: A caller with two tenants names none

- **WHEN** a caller with grants in two tenants sends a request for tenant data without naming one
- **THEN** the reply is `invalid_request` and shows no data of either

#### Scenario: A caller names a tenant without a grant

- **WHEN** a caller names a tenant for which it holds no grant
- **THEN** the reply is the same as for a tenant that doesn't exist

#### Scenario: A client waits for something new in a list

- **WHEN** a client reads a list in which it expects something new, and no operation of its own is unfinished
- **THEN** the reply may say when to read the list again, and the client doesn't ask sooner by itself

### Requirement: Commands use one route and one record

Every request for a domain action SHALL be submitted to the operations route with an action name, target, observed revision, input and `Idempotency-Key`. Cancellation and decisions by a person use their own common routes. The contract MUST publish an input schema and required permission for each action. The reply SHALL be the operation record, with 202 while the operation has not ended and 200 when it has. The record SHALL carry the action, target, revision, state, reason, correlation identifier and references to its receipts, evidence and cleanup. An equivalent retry MUST return the original operation and correlation identifier. The service MUST check that the caller may see the target before any other refusal, except for a missing tenant or purpose. That refusal MUST be the same for every target. After a lost reply, a client MUST keep the same key until it knows the outcome of that command, or until a retry with the same tenant and purpose gets `not_found`. It keeps the key when a retry gets the refusal for a missing tenant or purpose. After `not_found` it MUST NOT send the command under a new key by itself.

A caller SHALL be able to find by its key, with `GET /operations?key=`, an operation that it submitted, for as long as the record is kept and the caller may see it. The search covers only operations of the same tenant and effective principal. When it finds none, the reply MUST NOT show whether someone else used the key or whether a hidden operation exists. A key MUST NOT contain or reveal private details.

**Modified over `define-headless-api-shape`'s addition by extend-headless-api-shape (2026-12-30):** — that ratified change adds this requirement and has not been archived. This block keeps its rules and adds the refusal of a missing tenant or purpose, the lookup by key and how long a client keeps a key.

#### Scenario: A reply is lost

- **WHEN** a client repeats a command with the same key after losing the reply
- **THEN** it receives the original operation in its current state and no second operation exists

#### Scenario: A client was restarted before the reply arrived

- **WHEN** a client looks for its operation by the key that it saved, and finds none because the first request is still on its way
- **THEN** it may send the command again with the same key, and only one operation ever exists

#### Scenario: Another caller used the same key

- **WHEN** a caller looks for a key that only another caller has used
- **THEN** the reply is the same as for a key that nobody has used

#### Scenario: The caller may no longer see its own work

- **WHEN** a reply was lost, and the consent that the command relied on ends before the client looks again
- **THEN** the lookup finds nothing and a retry with the same purpose gets `not_found`, as for work that doesn't exist
- **AND** the client stops and doesn't send the command under a new key by itself

#### Scenario: A retry forgets the purpose

- **WHEN** a command was accepted, its reply was lost, and the retry is refused because it names no purpose
- **THEN** the client adds the purpose, keeps the key and receives the original operation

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

### Requirement: Decisions are bound to exact work

A decision record SHALL name the operation, intent fingerprint and revision and follow the delivery rules of `roles-authority-model` for parked decisions. An answer MUST repeat the fingerprint and revision. The same answer from the same person MUST return the recorded decision, and a different one MUST be refused as `idempotency_conflict`. A refused approval SHALL make the operation `cancelled`.

When an approval is withdrawn before the operation has ended, nothing more MUST be sent. The operation SHALL become `cancelled` if nothing was sent yet, and otherwise `suspended` until its outcome is proven or it is closed. When an approval is withdrawn after the operation has ended, the operation SHALL keep its state and reason. The decision SHALL show the withdrawal, and nothing further that rests on that approval MUST be sent.

A **standing policy** is a policy that a person with the authority for it approved in advance, and that approves named kinds of work within limits until an end date. Ordinary access rules are not one. When the domain's rules let a standing policy approve work, the service SHALL record a past decision that names the operation, its intent fingerprint and revision, and the policy with its version. The delivery rules for parked decisions don't apply to it. It MUST NOT be shown as a person's answer. A person whom the domain names MAY withdraw that approval like any other, and this SHALL NOT end the policy. A policy MUST NOT answer a decision that a rule reserves for a person.

**Modified over `define-headless-api-shape`'s addition by extend-headless-api-shape (2026-12-30):** — that ratified change adds this requirement and has not been archived. This block keeps its rules for an operation that has not ended, replaces its rule for a withdrawal after the operation has ended and adds approval by a standing policy.

#### Scenario: The work changed before the answer

- **WHEN** a person answers a decision with a fingerprint or revision that is no longer current
- **THEN** the reply is `revision_conflict` and the decision stays open

#### Scenario: The reply to an answer is lost

- **WHEN** the same person sends the same answer again
- **THEN** the reply is the recorded decision and nothing happens twice

#### Scenario: An approval is withdrawn after sending

- **WHEN** a person withdraws an approval after the work may have reached the provider and before the operation has ended
- **THEN** nothing more is sent and the operation is `suspended`, not `cancelled`

#### Scenario: An approval is withdrawn after the work has ended

- **WHEN** the operation that started a longer plan has `succeeded`, and a person withdraws its approval a week later
- **THEN** the operation still shows `succeeded`, and its decision shows who withdrew the approval and when
- **AND** nothing further that rests on that approval is sent

#### Scenario: A policy approved the work

- **WHEN** a standing policy approves an operation and a person looks at its decision
- **THEN** the decision names the policy and its version, and no person appears as the one who approved

### Requirement: Base codes with domain extensions

Every error reply SHALL carry a `code` from the published base set, a safe message and a correlation identifier. Every operation reason SHALL carry a code from the separate base set of reasons. A domain MAY add a `domainCode` to either. Each domain code MUST start with the domain's name, and the contract MUST give its meaning and the one base code or reason that it extends. The base code alone SHALL decide the HTTP status, the client's next action and whether a key is reused, except that a client keeps its key after a lost reply, as the rules for commands say. A domain code MUST NOT ask for different behavior. A domain MUST NOT change the meaning of a base code or put a domain code in the `code` field. `not_found` and `unauthenticated` MUST NOT carry a domain code, and no message or code may reveal work or records that the caller may not see. The one exception is that `resource_busy` MAY tell that a record or resource which the caller may see is held. It MUST NOT tell by whom or for what, unless the caller may see that.

**Modified over `define-headless-api-shape`'s addition by extend-headless-api-shape (2026-12-30):** — that ratified change adds this requirement and has not been archived. This block keeps its rules and adds two exceptions: for a key after a lost reply, and for what a busy reply may tell.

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

### Requirement: The shared check runs against a real factory

The shared check SHALL accept any adopting factory that supplies a reviewed declaration and a launcher for an isolated copy with synthetic data. The launcher MUST run outside the check's process in a disposable environment without credentials, and with no network except the check's test provider. The check MUST make its own requests with fresh unpredictable values, count effects at its own test provider, run its positive control and seeded defect, and reach its own verdict. It MUST refuse a managed target. It MUST test every common route, code, reason and state that applies to the declared scope, and also purposes, closing after a consent ends, finding an operation by its key, late withdrawal and approval by a policy where they apply. Any that it could not test MUST block the pass and be named. A pass on the check's own fixture MUST NOT count for a domain.

**Modified over `define-headless-api-shape`'s addition by extend-headless-api-shape (2026-12-30):** — that ratified change adds this requirement and has not been archived. This block keeps its rules and adds what the check must also test.

#### Scenario: A factory other than the fixture is checked

- **WHEN** an adopting factory starts its isolated copy and the check runs
- **THEN** the check tests that factory and reports a result for it

#### Scenario: One state could not be tested

- **WHEN** the check can't bring a factory that accepts commands into one of the applicable states
- **THEN** the result is blocked and names that state

#### Scenario: The launcher reports its own success

- **WHEN** a launcher supplies a verdict or recorded replies
- **THEN** the check ignores the verdict and fails the cases it couldn't observe itself

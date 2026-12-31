## MODIFIED Requirements

### Requirement: Worker credentials are distributed by reference into ephemeral job scope

A credential consumed by a worker lane (a model-provider token or comparable worker-consumed secret) SHALL be distributed by reference: the secret is held in a vault as a LONG-LIVED, NON-ROTATING headless token, the lane fetches it per job using the runner's own federated workload identity, and the fetched value lives only in ephemeral job scope (environment plus a per-job configuration directory) — never written to host state, never persisted past the job. Rotation SHALL be a vault write (effective the next job, no host administration), the vault's access log SHALL serve as the per-fetch audit record, and a refreshable session-state credential (one its consumer rewrites in place) SHALL NOT be distributed by any channel: it is the wrong class, because an ephemeral copy's refresh silently stales the master. Where a per-install fetch identity does not yet exist, service-scoped materialization of the same non-rotating class into the same ephemeral job scope is a permitted degraded mode whose rotation cost (host administration) SHALL be recorded as a gap.

A lane MAY instead name a key broker that holds a model-provider credential outside the agent's environment. The requirement "A key broker uses a model credential without giving it to the agent" then governs that credential's form, fetch, storage, use and audit, in place of the paragraph above. The lane definition SHALL state that choice, and a lane that states none SHALL use the delivery above. A lane that names a key broker SHALL NOT also deliver a model-provider credential into the job's environment.

#### Scenario: Rotation is one vault write

- **WHEN** the operator writes a new token version to the vault secret
- **THEN** the next job's fetch consumes the new version with no host access, no service restart, and no lane change

#### Scenario: The session-file class is refused distribution

- **WHEN** a refreshable session-state credential is proposed for vault distribution or per-job copying
- **THEN** it is non-conforming — the conforming distribution is a non-rotating headless token, and the session file remains at most host-profile state

#### Scenario: Host state stays clean

- **WHEN** a worker job that fetched its credential completes or crashes
- **THEN** no credential material persists outside the discarded job scope, and a stale host-profile credential cannot affect the lane

#### Scenario: The degraded mode is permitted and recorded

- **WHEN** an install has no per-job fetch identity and materializes the token at service scope instead
- **THEN** the lane conforms (same secret class, same ephemeral job consumption) and the install records rotation-requires-host-administration as an open gap

#### Scenario: A lane names no choice

- **WHEN** a lane definition does not name a key broker
- **THEN** its credential is fetched into ephemeral job scope as before and nothing in that lane has to change

#### Scenario: A lane tries to use both

- **WHEN** a lane names a key broker and also places a model-provider credential in the job's environment
- **THEN** the lane is non-conforming and its agent does not start

## ADDED Requirements

### Requirement: A key broker uses a model credential without giving it to the agent

A key broker SHALL call a model provider for an agent without giving the agent the credential. It SHALL run outside the environments of the agent, its runtime and the commands they run. It adds the credential to each approved call and returns only the provider's answer. It SHALL NOT hand the credential to any caller.

**The agent never sees the value.** The credential SHALL NOT enter an environment variable, file, command line or memory that the agent, its runtime or their commands can read. It SHALL NOT appear in an answer, error, log, record, output or snapshot. The broker SHALL withhold any answer that contains it.

**The broker gets it with its own identity.** A stored credential SHALL be held in an approved secret store, named by a credential binding and fetched with the broker's own workload identity. A short-lived token SHALL come straight from the provider in exchange for that identity. The identity SHALL reach only the credentials that broker uses, and the agent, its runtime and their commands SHALL NOT be able to use it. The broker SHALL keep the credential only in memory and discard it when the attempt ends. Rotating a stored credential SHALL be a write to the secret store that takes effect at the next attempt, with no change on the host.

**An enrolled host gains no new secret.** On an enrolled host, the broker's identity SHALL NOT need a new secret stored on that host. It SHALL NOT be the host's enrollment identity, which is limited to enrollment.

**The form may be long-lived or short-lived.** The credential MAY be a long-lived key, a key with a fixed expiry or a short-lived token. The broker SHOULD use the shortest-lived form that the provider and the installation support. It MAY replace a short-lived token by making a new exchange. It SHALL NOT hold a refreshable session login, which its consumer rewrites in place.

**Every use is approved and recorded.** The broker SHALL use a credential only under a runtime capability grant for the job it serves. It SHALL refuse calls after the grant expires or is withdrawn. The secret store or the provider SHALL log each fetch or exchange. The broker SHALL record each call with the attempt, credential reference, provider, model and decision, and never the value. If it cannot check the grant or write the record, it SHALL refuse the call. The factory's credential broker SHALL issue the grant after approval. When the host loses contact, the last successful check of the grant SHALL count only until the grant expires or the job's approved offline limit ends, whichever is first. A job without such a limit SHALL have no model calls while the grant cannot be checked.

#### Scenario: An agent makes a model call

- **WHEN** an agent with a current grant sends a call for an approved model through its key broker
- **THEN** the broker adds the credential, returns the answer and records the call, and the credential is readable nowhere in the agent's environment

#### Scenario: An agent looks for the credential

- **WHEN** an agent, its runtime or a command either one runs searches its environment, files, processes, logs and connections for the credential or for the broker's fetch identity
- **THEN** it finds neither and cannot fetch the credential itself

#### Scenario: A provider's answer contains the credential

- **WHEN** an answer from the provider contains the credential value
- **THEN** the broker withholds the answer and records that it did so, without the value

#### Scenario: Approval ends during a job

- **WHEN** the grant expires or is withdrawn while an agent is working
- **THEN** the broker refuses the next call and the agent receives no other credential

#### Scenario: Contact is lost during a job

- **WHEN** the host loses contact after a successful check and the job has an approved offline limit
- **THEN** calls may continue until the grant expires or that limit ends, and then the broker refuses them

#### Scenario: A short-lived token runs out during a job

- **WHEN** a short-lived token expires while the grant is still current
- **THEN** the broker makes a new exchange with its own identity, and the agent neither sees the token nor takes part

#### Scenario: An enrolled host is asked to store another secret

- **WHEN** a key broker on an enrolled host would need a new stored secret, or the host's enrollment identity, to get its credential
- **THEN** the key broker is refused on that host

#### Scenario: A key is rotated

- **WHEN** the operator writes a new version of the credential to the secret store
- **THEN** the next attempt uses the new version with no host access and no lane change

#### Scenario: A refreshable login is offered

- **WHEN** a lane proposes that its key broker hold a session login that the client rewrites when it refreshes
- **THEN** it is refused as the wrong kind of credential, whether the login is stored in a vault or on the host

#### Scenario: A call cannot be recorded

- **WHEN** the broker cannot write the call record, or cannot check the grant and no earlier check still counts
- **THEN** it does not send the call to the provider

### Requirement: A trial machine may hold a key broker's credential in a protected file

A key broker SHALL read its credential from a local file only during an approved trial on one named machine that has no identity able to fetch it. A named owner SHALL approve the trial before it starts. The approval SHALL name the machine, the credential reference and an end date at most 30 days later. It SHALL NOT renew itself. An organization SHALL run one such trial at a time, and another SHALL need a new approval that says why the identity is still missing.

During the trial:

- Only the account that runs the key broker, and the machine's administrators, SHALL be able to read the file. It SHALL NOT be reachable from the environments of the agent, its runtime or their commands.
- The credential SHALL be made for that trial and used nowhere else. It SHALL expire at the provider on or before the end date, and the provider SHALL limit what it can spend. A provider that lacks either control SHALL NOT be used for a trial.
- The machine SHALL NOT hold a worker enrollment lease, and its jobs SHALL use no protected data.
- The missing identity SHALL be recorded as an open gap with an owner.

After the end date the key broker SHALL refuse to use the file. The owner SHALL delete the file, revoke the credential at the provider and record both.

This is an exception only to the rules that a credential is fetched by reference and kept only in memory. That includes "Reference-delivered credential with operator-as-binding". Every other rule for a key broker SHALL still apply.

#### Scenario: A trial starts

- **WHEN** a named owner approves one machine, one trial credential and an end date within 30 days, and the file meets the rules above
- **THEN** the key broker may use the credential, and the missing identity is on record as an open gap

#### Scenario: The trial ends

- **WHEN** the end date passes while the file is still on the machine
- **THEN** the key broker refuses to use it, and the gap stays open until the file is deleted and the credential is revoked

#### Scenario: Other accounts can read the file

- **WHEN** an account other than the key broker's or an administrator's can read the credential file
- **THEN** the key broker refuses to start

#### Scenario: An enrolled host asks for a trial

- **WHEN** a machine with a worker enrollment lease, or a job with protected data, is proposed for the trial
- **THEN** it is refused, and the broker must get the credential with its own identity

# clearing-dispatch-boundary Specification (delta)

## ADDED Requirements

### Requirement: The clearing boundary admits a read-only QA workload preflight

The closed register SHALL admit a `qa-workload-preflight` operation that
returns bounded evidence about one approved QA workload on an already enrolled
artifact-only CPC OmniWorker. The hosted clearing boundary SHALL verify the
authenticated portfolio origin, the current job approval, the admitted workload
digest, the single enrolled worker and the scope of the private QA request
before allocating a runner. The admission SHALL be single-use and expire.

The worker MAY resolve the admitted private QA hostname, read the approved
metadata over trusted HTTPS and report observed browser-session readiness.
It SHALL complete within five minutes. Its job SHALL have zero token scopes,
zero secret references and zero checkouts. The operation SHALL carry no
arbitrary commands, credentials or fixtures, perform no application or
repository mutation, and dispose of any runner temporary files. Sign-in
SHALL remain manual.

The hosted finalizer SHALL verify the approved job and dispatch correlation,
the worker identity and the result schema before serving a receipt to the
originator. The receipt SHALL state the workload digest, issuer-approved job
and run reference, private DNS, TLS and browser-session status, and that no
fixture was sent. It SHALL carry no release verdict or test outcome claim.

#### Scenario: A bound approval reaches its enrolled worker

- **WHEN** the authenticated portfolio submits a current unconsumed approval for the admitted workload and worker
- **THEN** the existing clearing workflow SHALL authorize only that worker and SHALL correlate its verified receipt to the request

#### Scenario: A request exceeds its approved binding

- **WHEN** the approval is absent, expired or consumed, or the caller, workload digest, worker or destination differs from the binding
- **THEN** the clearing boundary SHALL refuse the request before any worker runs

#### Scenario: Browser readiness is unavailable

- **WHEN** the enrolled worker verifies private DNS and trusted HTTPS but cannot attest an interactive browser session
- **THEN** the receipt SHALL report the browser session as unavailable and SHALL withhold successful preflight status

#### Scenario: A receipt fails the finalizer checks

- **WHEN** a receipt fails verification of its schema, job and run correlation, worker or immutable workload digest
- **THEN** the finalizer SHALL refuse to publish it as an accepted result

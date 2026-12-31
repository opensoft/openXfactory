## MODIFIED Requirements

### Requirement: A test never starts real work

From the first release that offers the service, omniGate SHALL run in exactly one of three
modes. The mode SHALL be set at start, SHALL NOT change while omniGate runs and SHALL appear
in every permit and record.

- **Standalone test:** every component around omniGate is a stand-in.
- **Combination test:** the launcher and the machine side are the real programs under test. They run only on disposable test machines that hold no real input. Every other component is a stand-in, except that the real clock MAY be used.
- **Real work:** no component is a stand-in. Watching real work without starting any also belongs here.

In every mode omniGate SHALL accept only components with an identity that is valid for that
mode. In a test mode, that identity SHALL be issued for that one test. In real work, each
service that omniGate relies on, including the one that enrolls machines, SHALL be on a list
of approved services. Whoever owns that running copy of omniGate SHALL approve the list, and
omniGate SHALL NOT change it. A machine SHALL prove itself with a current lease, or with
another proof that the shared rules accept, from the approved enrollment service. This does
not change who may join a ring. No component SHALL hold both kinds of identity. omniGate SHALL refuse to start while its settings
name a component whose identity does not fit the mode, and SHALL NOT use an answer from one.

In both test modes omniGate SHALL create its own signing keys for that test and SHALL refuse
a key supplied from outside. A disposable test machine SHALL be set up for one test, SHALL
trust only the keys of that test and SHALL never be enrolled for real work. An enrolled
machine SHALL never accept the keys of a test. A real machine side and an omniGate that runs
real work SHALL refuse a permit from a test mode and a permit whose key they do not trust.

The only exception to a proof from the approved enrollment service is a current temporary host
record, as the `foundry-orchestration` requirement "Temporary host record for first tests"
defines. In real work omniGate SHALL accept the key that such a record names as the proof of that
one host, and only for the work that the record allows. A record SHALL NOT count in either test
mode. Every other rule in this requirement SHALL apply unchanged.

**Modified over `give-omnigate-its-own-triad`'s addition by add-temporary-host-record (2026-12-30):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds the temporary host record as the only exception to a proof from the approved enrollment service.

#### Scenario: Fake approvals meet a real machine
- **WHEN** the settings combine a stand-in for approvals with an enrolled machine
- **THEN** omniGate refuses to start, because that machine has no identity from this test, and names the setting
- **AND** that machine would refuse a permit from this omniGate

#### Scenario: A test names a real service
- **WHEN** the settings for a test name the real service for approvals or credentials
- **THEN** omniGate refuses to start and names the setting

#### Scenario: A stand-in is left in the settings for real work
- **WHEN** omniGate is started for real work and its settings name a stand-in
- **THEN** omniGate refuses to start and names the setting

#### Scenario: A volunteer's machine joins an open ring
- **WHEN** a machine has a current lease from the approved enrollment service and its owner has joined an open ring under that ring's terms
- **THEN** omniGate accepts the machine's identity without a separate approval of that machine

#### Scenario: A component with the wrong identity answers
- **WHEN** a component whose identity does not fit the mode answers while omniGate runs
- **THEN** omniGate does not use the answer, and nothing starts because of it

#### Scenario: A test is given a real key
- **WHEN** the settings for a test supply a signing key from outside the test
- **THEN** omniGate refuses to start

#### Scenario: Someone gives an enrolled machine the keys of a test
- **WHEN** a test's keys are offered to a machine that is enrolled for real work
- **THEN** the machine does not accept them and starts nothing for that test

#### Scenario: A test permit reaches a real machine
- **WHEN** a permit from either test mode is presented to a real machine side or to an omniGate that runs real work
- **THEN** it is refused, no input is released and nothing starts

#### Scenario: A first test host has no lease
- **WHEN** omniGate runs real work and a host without a lease signs with the key that its current temporary host record names
- **THEN** omniGate accepts that host's identity for the work that the record allows and for nothing else

#### Scenario: A temporary host record is offered to a test
- **WHEN** a host offers a temporary host record to an omniGate that runs in either test mode
- **THEN** the record does not count, and nothing starts on that host

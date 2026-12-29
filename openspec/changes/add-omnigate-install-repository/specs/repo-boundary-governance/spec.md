## ADDED Requirements

### Requirement: Private omniGate-Install repository for each client

Each client that runs omniGate SHALL keep the settings of its own installs in a private repository
named `omniGate-Install`, in a place that the client controls. A **client** is a company that runs
its own omniGate, and Opensoft is one of them. The client SHALL decide who can read and change the
repository. Installing or running omniGate SHALL NOT require a client to share it with Opensoft or
with another client.

The repository SHALL have one folder for each install. Each folder SHALL record the exact omniGate
version and digest and the client's own settings, such as machine names, addresses, limits and
connections. It SHALL name each key that is needed and where the client keeps it.

The repository SHALL NOT contain a key, another client's settings or omniGate's product code. A
check SHALL refuse common kinds of keys and a folder with missing or unknown settings. A setting
SHALL NOT weaken a shared omniGate rule.

#### Scenario: Two clients install the same version
- **WHEN** two clients install the same omniGate release with different machines and limits
- **THEN** each keeps its settings in its own private repository
- **AND** neither can see the other's settings

#### Scenario: Someone adds a key
- **WHEN** a change adds a token or a private key to an install
- **THEN** the check refuses it and names the file without repeating the key

#### Scenario: Opensoft installs omniGate
- **WHEN** Opensoft installs omniGate for its own use
- **THEN** it uses the same released installer as any other client and keeps its settings in its own private repository

### Requirement: A tenant repository points to an exact install version

A client's tenant repository MAY point to its `omniGate-Install`. It SHALL then record one exact
commit. A change in `omniGate-Install` SHALL reach the running installation only after a reviewed
change moves that commit.

#### Scenario: A setting changes
- **WHEN** a client merges a new limit in its `omniGate-Install`
- **THEN** the running installation keeps the old limit until the tenant repository moves to the new commit

#### Scenario: A setting causes a problem
- **WHEN** the new limit causes a problem
- **THEN** moving the tenant repository back to the earlier commit restores the earlier settings

### Requirement: Public omniGate install material

The installer, templates, checks and guides that every client uses SHALL live in the public
repository `omniGate-code` and SHALL be released with omniGate. They SHALL cover install, upgrade,
backup, restore and recovery. They SHALL use only values reserved for examples. None of omniGate's
public repositories SHALL contain any client's real machine name, address, account, limit,
connection, key or key location. A required check SHALL refuse a change that breaks this rule.

The installer SHALL install only released omniGate versions and SHALL verify the exact version and
digest. An upgrade SHALL show what it would change before it changes anything. It SHALL NOT
overwrite a client's setting without the client's approval, and the client SHALL be able to return
to the versions it recorded before.

#### Scenario: A public change contains real details
- **WHEN** a change adds a real machine name, address, account or key to omniGate's public repositories
- **THEN** the check refuses it before it merges
- **AND** the message says to put a setting in the client's own `omniGate-Install`, and a key in its key store

#### Scenario: Someone outside Opensoft installs omniGate
- **WHEN** a person with no access to Opensoft follows the guide from a fresh checkout
- **THEN** they can create their own `omniGate-Install` and install a released version

#### Scenario: A release does not match its digest
- **WHEN** the downloaded omniGate release does not match the digest the installer expects
- **THEN** the installer stops and changes nothing

#### Scenario: An upgrade needs a new setting
- **WHEN** a new version needs a setting that the install does not have
- **THEN** the installer names the setting and waits for the client's value
- **AND** the running version stays in place

#### Scenario: An upgrade fails
- **WHEN** an upgrade does not pass its checks
- **THEN** the client can return to the recorded versions with its own settings unchanged

## ADDED Requirements

### Requirement: omniGate install repository boundary

omniGate's shared install material SHALL live in a public, independently released repository named
`omniGate-Install`. It SHALL own the installer, the templates, the checks, and the guides for
install, upgrade, backup, restore and recovery. It SHALL install only released omniGate versions
and SHALL verify the exact version and digest it installs. It SHALL NOT contain omniGate's product
code or restate a shared contract.

The repository SHALL NOT contain any client's real machine name, address, account, limit,
connection, key or key location. This applies to Opensoft as well. Templates and examples SHALL use
values reserved for examples. A required check SHALL refuse a change that breaks this rule.

Creating the repository SHALL need the owner's separate approval. Adding it to the xFactory
aggregation SHALL be a separate reviewed change.

#### Scenario: A change contains real deployment details
- **WHEN** a change adds a real machine name, address, account or key to `omniGate-Install`
- **THEN** the check refuses it before it merges
- **AND** the message says to put it in the client's own install directory

#### Scenario: Someone outside Opensoft installs omniGate
- **WHEN** a person with no access to Opensoft follows the guide from a fresh checkout
- **THEN** they can create an install directory and install a released version without a private repository

#### Scenario: A release does not match its digest
- **WHEN** the downloaded omniGate release does not match the digest the installer expects
- **THEN** the installer stops and changes nothing

### Requirement: Each client manages its own omniGate install directory

Each client SHALL keep one install directory for each omniGate installation, in a private place that
the client controls. The directory SHALL record the exact omniGate and installer versions and the
client's own settings. It SHALL name each key that is needed and where the client keeps it, and
SHALL NOT contain a key. The client SHALL decide who can read and change it. Installing or running
omniGate SHALL NOT require a client to share the directory or its contents with Opensoft or with
another client.

An upgrade SHALL show what it would change before it changes anything. It SHALL NOT overwrite a
client's setting without the client's approval, and the client SHALL be able to return to the
versions it recorded before. A client's settings SHALL NOT weaken a shared omniGate rule.

#### Scenario: Two clients install the same version
- **WHEN** two clients install the same omniGate release with different machines and limits
- **THEN** each keeps its values in its own directory
- **AND** neither can see the other's values through the shared repository

#### Scenario: An upgrade needs a new setting
- **WHEN** a new version needs a setting that the directory does not have
- **THEN** the installer names the setting and waits for the client's value
- **AND** the running version stays in place

#### Scenario: An upgrade fails
- **WHEN** an upgrade does not pass its checks
- **THEN** the client can return to the recorded versions with its own settings unchanged

#### Scenario: Opensoft installs omniGate
- **WHEN** Opensoft installs omniGate for its own use
- **THEN** it uses the same released installer and keeps its details in its own private directory

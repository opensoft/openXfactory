---
Status: draft
Authored: 2026-12-29
Kind: governance
code_surface: openxFactory (repository boundary only; an install repository has its own code surface)
target_release: implemented (repository creation after review, no contract release)
---

# Keep each client's omniGate settings in its own private repository

## Why

omniGate's code and rules are meant to be public. The details of one install are not: machine
names, addresses, limits and connections show an attacker where to look. Each client also needs
to change them without waiting for anyone else.

A **client** here is a company that runs its own omniGate. Opensoft is one of them.

## What Changes

- **Each client keeps a private `omniGate-Install` repository.** It holds the settings of that
  client's own installs, one folder per install.
- **The client's tenant repository can point to it,** at one exact commit.
- **The installer, templates and guides stay public,** in `omniGate-code`. Every client can use
  them, and they hold only made-up values.
- **Keys stay in the client's key store.** An install only names them.
- **Never overwrite a client's settings.** An upgrade shows what would change and can be undone.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`repo-boundary-governance`](specs/repo-boundary-governance/spec.md) gains the boundary of an
  omniGate-Install repository and of the public install material.

## Impact

- **omniGate-code** gains the public install material. omniGate's repositories are ratified in
  [pull request 1414](https://github.com/opensoft/openXfactory/pull/1414).
- **Opensoft's own `omniGate-Install`** exists since December 29, 2026. It is private and holds
  only an empty template and a check. The owner approved creating it before this change was ratified.
- **There is nothing to install yet.** The
  [omniGate roadmap](https://github.com/opensoft/omniGate/blob/main/ROADMAP.md) shows when the
  service is planned.
- **Existing install repositories** keep their boundaries.
- **Clients** need a private repository and a person responsible for it.

This change installs nothing and moves no existing settings.

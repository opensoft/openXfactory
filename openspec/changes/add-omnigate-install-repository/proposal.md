---
Status: draft
Authored: 2026-12-29
Kind: governance
code_surface: openxFactory (repository boundary only; the new repository gets its own code surface when it exists)
target_release: implemented (repository creation after review, no contract release)
---

# Give omniGate an install repository that holds no client details

## Why

omniGate's code and rules are meant to be public. The details of one deployment are not: machine
names, addresses, limits and connections show an attacker where to look. Each client also needs
to change them without waiting for anyone else.

Neither set belongs with the other, and today neither has a home.

## What Changes

- **Add a public `omniGate-Install` repository.** It holds the installer, templates, checks and
  guides that every client uses.
- **Give each client its own install directory.** The client keeps it in a private place that it
  controls and manages it itself.
- **Keep every client detail out of the shared repository,** including Opensoft's. Opensoft
  installs omniGate the same way as any other client.
- **Never overwrite a client's settings.** An upgrade shows what would change and can be undone.
- **Move the [omniGate roadmap](../../../docs/omnigate-roadmap.md) to the `omniGate` repository**
  once that exists. openXfactory keeps a link, so there is one copy to maintain.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`repo-boundary-governance`](specs/repo-boundary-governance/spec.md) gains the boundary of
  omniGate-Install and of a client's install directory.

## Impact

- **omniGate** stays free of deployment details. Its repositories are proposed in
  [pull request 1414](https://github.com/opensoft/openXfactory/pull/1414).
- **omniGate-Install** installs released omniGate versions. It can hold its rules and checks before
  the service exists, but it has nothing to install until then.
- **Existing install repositories** keep their boundaries. Some hold one directory per client in a
  shared private repository. This one does not, because it is public.
- **Clients** need a private place for their directory and a person responsible for it.

This change creates no repository, installs nothing and moves no existing settings.

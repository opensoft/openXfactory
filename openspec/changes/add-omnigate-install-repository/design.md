## Context

omniGate is public, and each client runs its own. An earlier version of this draft proposed a
public `omniGate-Install` without any settings, and left it to each client where to keep its own.
On December 29, 2026 the owner decided that `omniGate-Install` is private and holds the settings,
and that the installer and templates go in `omniGate-code`.

## Goals / Non-Goals

**Goals:** anyone can install omniGate, each client controls its own installs, and no client's
details reach a public place or another client.

**Non-goals:** building the installer, choosing where a client hosts omniGate, or changing another
install repository.

## Who holds what

| Place | Holds | Who can see it |
| --- | --- | --- |
| omniGate's three repositories | Code, rules and tests | Everyone |
| `omniGate-code`, one of the three | Also the installer, templates with made-up values, checks, and guides for install, upgrade, backup and recovery | Everyone |
| A client's `omniGate-Install` | One folder per install: exact versions, machine names, addresses, limits, connections and the names of keys | Only that client and people it chooses |
| The client's tenant repository | The exact commit of its `omniGate-Install` that is in use | Only that client and people it chooses |
| The client's key store | The keys themselves | Only the services that need them |

## Decisions

### 1. One private repository per client

The name is the same for every client, and each one is in the client's own organization. Clients
never share a repository, so none can see another's settings or has to wait for its reviews.

### 2. One folder per install

A client may run more than one omniGate, for example one for tests and one for real work. Each
gets its own folder with its own versions and settings.

### 3. Let the tenant repository point to it

A tenant repository describes everything that a client runs. It records one exact commit of
`omniGate-Install`. Changing a setting and putting it into use are then two separate reviews.

### 4. Keep the shared install material public, in omniGate-code

It is released together with the code, so an installer always fits its version. A
public installer can be checked by the people who run it. An outside client needs no access from
Opensoft.

### 5. Name keys, never store them

An install says which key is needed and where the client keeps it. A copied repository then
reveals no key.

### 6. Treat Opensoft as a client

Opensoft's own values stay in its private `omniGate-Install`. The public installer does not
depend on them.

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| A public `omniGate-Install` with no settings | Leaves each client's settings without a named home. The owner decided against it. |
| One private repository with a folder per client | Clients need access from Opensoft and can see each other's details. |
| Keep the settings only in the tenant repository | Every change to an omniGate setting would then be a change to everything the client runs. |
| A separate public repository for the installer | One more repository to release and keep in step with the code. |
| Only a guide, with no shared installer | Every client writes its own steps, and mistakes repeat. |

## Migration Plan

1. Create Opensoft's private repository with an empty template and its check. Done on December 29, 2026.
2. The owner ratifies this change.
3. Add the installer and templates to omniGate-code once the first service release exists. The
   template in Opensoft's repository then goes away, so that only one remains.
4. Install into an empty test folder. Upgrade it and undo the upgrade.
5. Install Opensoft's own omniGate the same way, and point its tenant repository to it.

To go back, a client returns to an earlier commit of its `omniGate-Install` and reinstalls the
versions recorded there.

## Risks / Trade-offs

- **Someone commits a key.** A check refuses common kinds of keys. It can miss an unusual one, so
  a key that was committed must be replaced, not only deleted.
- **Someone copies real values into a public repository.** Public templates use only values
  reserved for examples, and a check refuses others. It can miss a name that looks harmless.
- **Clients fall behind on versions.** Releases say which versions are supported and which fix a
  security problem.

## Open Questions

- Does the machine-side program use this installer or keep its own?
- Which kind of hosting does the first installer support?

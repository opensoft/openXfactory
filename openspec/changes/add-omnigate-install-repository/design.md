## Context

Existing install repositories are private, and some keep a directory for each client inside the
shared repository. That suits a team that runs every installation itself. omniGate is different:
each client runs its own, and the code is public.

## Goals / Non-Goals

**Goals:** anyone can install omniGate, each client controls its own deployment, and no client's
details reach a public place.

**Non-goals:** building the installer, choosing where a client hosts omniGate, or changing another
install repository.

## Who holds what

| Place | Holds | Who can see it |
| --- | --- | --- |
| omniGate's three repositories | Code, rules and tests | Everyone |
| `omniGate-Install` | Installer, templates with made-up values, checks, and guides for install, upgrade, backup and recovery | Everyone |
| A client's install directory | Selected versions, machine names, addresses, limits, connections and the names of keys | Only that client and people it chooses |
| The client's key store | The keys themselves | Only the services that need them |

## Decisions

### 1. Make the shared repository public

It holds nothing that belongs to a client, so secrecy would protect nothing. A public installer
can be checked by the people who run it, and an outside client needs no access from Opensoft.

### 2. Keep the client's directory outside it

A directory per client in the shared repository would show every client's details to the others,
or to everyone. It would also make each client wait for a shared review.

### 3. Create the directory from a template

The installer asks for the client's values and writes a new directory. The client puts it under
its own version control. The directory records the exact omniGate and installer versions, so the
same installation can be rebuilt.

### 4. Name keys, never store them

The directory says which key is needed and where the client keeps it. A copied directory then
reveals no key.

### 5. Treat Opensoft as a client

If Opensoft's own values sat in the shared repository, they would be public, and the installer
would quietly depend on them.

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| Put install files in `omniGate-code` | Mixes the product with how one client runs it, and ties their releases together. |
| A private shared repository with a directory per client | Clients need access from Opensoft and can see each other's details. |
| Only a guide, with no shared installer | Every client writes its own steps, and mistakes repeat. |

## Migration Plan

1. The owner ratifies this change and separately approves creating the repository.
2. Create it with its boundary check before any other content.
3. Add the installer and templates once the first omniGate release exists.
4. Install into an empty test directory. Upgrade it and undo the upgrade.
5. Install Opensoft's own omniGate the same way.

To go back, a client restores its directory and reinstalls the versions it recorded.

## Risks / Trade-offs

- **Someone commits real values to the public repository.** A check refuses them before merging.
  It can miss a name that looks harmless, so templates use only reserved example values.
- **Clients fall behind on versions.** Releases say which versions are supported and which fix a
  security problem.
- **A client loses its directory.** The guide requires a backup, and the installer can check it.

## Open Questions

- Does the machine-side program use this installer or keep its own?
- Which kind of hosting does the first installer support?

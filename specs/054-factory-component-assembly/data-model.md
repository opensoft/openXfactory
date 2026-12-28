# Assembly graph

Each direct selection is a gitlink with one matching HTTPS submodule and
one pinned contract manifest. The immutable revision and tree digest cover
the child's recorded spec and code gitlinks. Each child verifies its own pin
files. xMuscle has one additional edge to the Foundry. No spec or code leaf
owns a gitlink in this version. No service state is stored.

# Implementation plan

Use the existing strict YAML loader in a packet-only helper. Integrate it in the proposal and document-health readers, keeping support manifests separate. Compare raw origin lines during archive retention. Prove the old writer still emits the legacy form and refuses existing extension declarations. Check the current and proposed spellings against representative and historical packets using the local, offline comparison job. No change to the installer, lock, or consumer revisions.

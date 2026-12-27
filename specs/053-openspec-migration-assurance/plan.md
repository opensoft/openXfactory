# Implementation plan

Use Git object snapshots, the packet reader introduced by 052, the existing pinned installer and shared validation entrypoint. Emit a machine-readable trace, before/after differences, individual validation receipts, archive comparisons and a human review queue. Run on the pilot and on adversarial fixtures in isolation. An incomplete run must fail closed. Keep version-specific artifacts outside the factory.

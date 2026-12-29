# Feature 052 verification

- [x] [O] T001 Implement shared packet parsing and historical retention. files: scripts/doc_health/packet_metadata.py, scripts/doc_health/proposal_origin.py, scripts/proposal-support.py. verify: python3 -m pytest tests/doc-health/test_proposal_origin.py tests/proposal-support
- [x] [O] T002 Verify mixed forms, provenance, lineage and archive behavior. files: tests/proposal-support/test_proposal_support.py. verify: python3 -m pytest tests/proposal-support tests/former_id_arrival tests/packet_reference

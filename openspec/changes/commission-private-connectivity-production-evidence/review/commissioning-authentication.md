# T023 protected source and release evidence authentication

Status: record

This registration carries forward the exact accepted commissioning history and adds only the T023 release binding under the approved definition. The two human decisions cover the actual source and release evidence.

> I authenticate the protected-main evidence for 1caab367.

Protected coordinator 1caab36751dc1af729afe94ea1509c4fb9a09114 passed both measured source lanes and its evaluated quality gate. The authenticated qualification evidence SHA-256 is ddc832067149680c229f3440470a7f966c2d7c55d65e0ca1e0f1ad7fec1e6118.

> I accept the T023 release evidence for t023-headscale-0.29.7-rc.1, packet SHA-256 cb8ce165cda7681491192c15c2a706729dac722aee5cdb0cad5195067470c55e.

The release receipt and its evidence remain under private Headscale-Install custody. The existing Q0 and rollout boundaries apply.

```json
{
  "content_sha256": "d519283aa9d0b50b786afbd340ba188a4783d72df43c896d5e12b9a18093f122",
  "custodian": "Brett Heap",
  "decision": "accepted",
  "reviewed_at": "2026-11-23T01:30:44.3882162+00:00",
  "reviewed_manifest": {
    "commit": "76da5b610b60bdc9529db60de1d324ad3de53bac",
    "path": "specs/043-private-connectivity-production/evidence/commissioning.json",
    "repository": "opensoft/openxfactory",
    "sha256": "3920be953035b9158cb992abfc95b8fb7eb6bf501756778a9aad6e286abcc0a4"
  },
  "schema": "043-source-authentication-v1"
}
```

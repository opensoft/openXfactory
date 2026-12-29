from hashlib import sha256
from pathlib import Path

import yaml


def original_examples():
    root = Path(__file__).resolve().parents[2] / "contracts/worker-enrollment/examples"
    result = []
    for estate, digest in [
        ("fleet", "bd28fe64cfbd8ca62573da474feab050d3596822e289449f427f7b6b4db3719c"),
        ("temp", "d9878f62c735915c58c7ab66c128417523bf6e8544e15d9a4a9ce94c8eb19514"),
    ]:
        raw = (root / (estate + "-enrollment-request.example.yaml")).read_bytes()
        assert sha256(raw).hexdigest() == digest
        doc = yaml.safe_load(raw)
        assert doc["schema_version"] == 1 and "ring" not in doc and "rings" not in doc
        result.append(doc["estate"])
    return result

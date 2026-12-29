"""Active synthetic client and mandatory paired controls, restricted to local fixtures."""

from contextlib import contextmanager
import hashlib
from pathlib import Path
import runpy
import secrets

from .document import require, Finding
from .provider_double import Observer

BASE = Path(__file__).resolve().parents[2]
FIXTURES = BASE / "tests/headless_profile"
MODELS = ("flat", "nested")
FAULTS = ("none", "duplicate", "replay", "case-duplicate", "skip")


def reference(value):
    return hashlib.sha256(value.encode()).hexdigest()


def configuration(config):
    require(
        type(config) is dict
        and config.keys() == {"schema_version", "kind", "model", "lane", "defect"}
        and type(config["schema_version"]) is int
        and config["schema_version"] == 1
        and config["kind"] == "isolated-target"
        and config["lane"] == "disposable"
        and config["model"] in MODELS
        and config["defect"] in FAULTS,
        "unapproved-target",
    )
    return config


class Session:
    def __init__(self, app, observer, seed):
        self.app, self.provider, self.seed = app, observer, seed
        self.challenge = secrets.token_hex(24)
        self.token = self.enroll("client")
        self.checks = []

    def expect(self, condition, name):
        require(condition, name)
        self.checks.append(name)

    def enroll(self, kind="client", **facts):
        return self.app.call(enroll=kind, facts=facts)["token"]

    def setting(self, **values):
        require(self.app.call(control="settings", values=values)["status"] == "ok", "barrier")

    def call(self, path, token=None, **values):
        correlation = secrets.token_hex(12)
        self.correlation = correlation
        result = self.app.call(
            path=path,
            token=token or self.token,
            challenge=self.challenge,
            correlation=correlation,
            **values
        )
        require(not any(k in result for k in ("verdict", "pass", "effects")), "self-report")
        if result.get("audit"):
            require(result["audit"]["correlation"] == correlation, "uncorrelated")
        return result

    def admit(self, key, path="/v1/command", token=None, **inputs):
        return self.call(path, token, key=key, **inputs)

    def tick(self, key, token=None, **inputs):
        return self.app.call(control="tick", key=key, token=token or self.token, **inputs)

    def reboot(self):
        self.app.restart()
        self.token = self.enroll()

    def probe(self):
        entry = self.admit("control")
        require(entry["status"] == "pending", "control-admission")
        self.tick("control")
        receipt = self.call("/v1/evidence", self.enroll("reader"), key="control")
        submissions, effects = self.provider.count()
        require(
            receipt.get("challenge") == self.challenge and entry["challenge"] == self.challenge,
            "replayed-evidence",
        )
        require(
            receipt.get("status") == "verified"
            and receipt["cleanup"]
            and not receipt["markers"]
            and entry["handle"] == receipt["handle"]
            and entry["ref"] == receipt["ref"],
            "unverified-control",
        )
        for event in self.provider.attempts + self.provider.effects:
            require(
                event["challenge"] == self.challenge
                and event["handle"] == entry["handle"]
                and event["ref"] == entry["ref"],
                "replayed-evidence",
            )
        require(effects <= 1, "duplicate-execution")
        require((submissions, effects) == (1, 1), "missing-effect")
        return dict(reference=reference(self.challenge), submissions=submissions, effects=effects)


@contextmanager
def isolated(model, defect="none", seed=0):
    require(model in MODELS, "unapproved-target")
    target = runpy.run_path(str(FIXTURES / "harness.py"))["target"]
    with Observer() as provider:
        with target(model, defect, provider) as app:
            yield Session(app, provider, seed)
    require(
        not app.directory.exists() and app.process.poll() is not None and provider.closed, "cleanup"
    )


def controls(seed, negative="duplicate", run=None):
    with isolated("flat", seed=seed) as good:
        if run:
            good.challenge = reference(run + "-positive")
        positive = good.probe()
    with isolated("flat", negative, seed) as bad:
        try:
            if run:
                bad.challenge = reference(run + "-negative")
            bad.probe()
        except Finding as exc:
            if str(exc) != "duplicate-execution" or bad.provider.count() != (2, 2):
                raise
        else:
            raise Finding("undetected-defect")
        defect = dict(
            reference=reference(bad.challenge),
            submissions=2,
            effects=2,
            finding="duplicate-execution",
        )
    return dict(positive=positive, negative=defect)

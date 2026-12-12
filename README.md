# CI Healer Sandbox

Seeded failure scenarios for [CI Healer](https://github.com/GeltraxGT/ci-healer)
(Crazy Concepts #3). **Every failure here is intentional and labelled** — this
repo exists so the agent can diagnose real failing GitHub Actions runs and
open real fix PRs against them. No real project is broken for the demo.

| Scenario | Failure class | Expected agent behaviour |
|---|---|---|
| `scenarios/missing-dependency` | `missing-dependency` | Diagnose `ModuleNotFoundError: requests`, PR adds it to `requirements.txt` |
| `scenarios/action-version` | `action-version` | Diagnose unresolvable `actions/setup-python@v9`, PR bumps to `v5` |
| `scenarios/workflow-config` | `workflow-config` | Diagnose invalid Python `3.99`, PR fixes to `3.12` |
| `scenarios/test-assertion` | `test-assertion` | Diagnose, then **refuse** — the agent never edits tests to make them pass |

Each scenario has its own workflow under `.github/workflows/` with path
filters, so a fix PR only re-runs its own scenario.

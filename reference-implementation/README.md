# Reference Implementation (v2 skeleton)

UNTESTED against real systems. Framework-agnostic and stubbed. It illustrates where controls sit; it does not demonstrate model quality, latency, cost or any Databricks service.

Files: `agent.py` (registry, policy gate, grounding check, approval stub, trace stub), `agent_v2.py` (retries, escalation, budgets), `eval_harness.py` (evaluation skeleton), `tests/test_failure_modes.py` (5 tests of control logic).

Run: `python tests/test_failure_modes.py`

Not covered: model variability, degraded data quality, real identity, real approval routing, real tracing. See the main README for limitations and docs links.

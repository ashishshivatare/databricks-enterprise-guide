# Part 4: Reference Implementation, Test Findings and Limitations

## What it is
A small, framework-agnostic Python skeleton that shows where each Field Guide control sits in code: a tool registry with scoped roles, a policy gate, a grounding check, default-deny human approval for irreversible tools, bounded retries, a latency budget log, a trace stub, and an evaluation harness.

## What was tested
Five unit tests exercise the skeleton's own control logic: poor grounding escalates, tool failure retries a bounded number of times and then fails, a user without the role is denied, an irreversible tool is blocked without approval, and an approved action runs. All five pass.

## Failure-mode coverage
| Failure mode | Covered by tests |
|---|---|
| Poor grounding | Yes (stubbed check) |
| Tool failure | Yes |
| Permission failure | Yes |
| Unsafe action path | Yes |
| Human escalation | Partly (ungrounded cases escalate; no real approver integration) |
| Model variability | No, requires a real model |
| Degraded data quality | No, requires real data |

## Limitations
- The tests prove the control logic, not any Databricks service, model, or data source.
- Grounding, identity, approval, and tracing are stubs. Real versions should use the platform's governance and observability capabilities; see [Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/) and [agent observability and quality](https://docs.databricks.com/aws/en/mlflow3/genai/agent-observability-and-quality).
- No latency or cost numbers are reported, because none were measured against a real system.
- Cloud-specific identity and networking were not exercised.

## Next steps for adopters
Replace each stub, add a real evaluation dataset including bad cases, test model variability and data degradation, then score the seven production dimensions with real evidence.

\newpage

# Appendix: Reusable assets
Readiness Scorecard (Part 1C), Discovery Question Bank (Part 1B), Production Readiness scoring table (Part 3), ADR template (Part 3 appendix), and the reference implementation skeleton.

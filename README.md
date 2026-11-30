# Databricks Enterprise AI Discovery & Architecture Field Guide

A practical guide to deciding whether an enterprise AI or agent use case should be built on Databricks, how to architect it, and what must be proven before recommending it for production.

![Field Guide arc](docs/diagrams/dec_diagram_01_guide_arc.png)

> **Status: v1, open for critique.** The guide is conceptual and cloud-neutral. The reference implementation is an illustrative skeleton with stubbed controls. See [Limitations](#limitations). No client, dataset, or engagement is represented anywhere in this repository.

## What is in the guide

| Part | Question | Read |
|---|---|---|
| 1. Qualify | Should this be built, and in what form? | [part1-qualify.md](./docs/field-guide/part1-qualify.md) |
| 2. Architect | How should it be designed, and what are the trade-offs? | [part2-architect.md](./docs/field-guide/part2-architect.md) |
| 3. Prove | What must be demonstrated before production? | [part3-prove.md](./docs/field-guide/part3-prove.md), [ADR templates](docs/field-guide/part3-adr-templates.md) |
| 4. Implement | What does a governed agent skeleton look like? | [part4-reference-implementation.md](./docs/field-guide/part4-reference-implementation.md) |

The full guide is also available as [PDF](./docs/field-guide/Databricks_Enterprise_AI_Field_Guide.pdf) and [Word](./docs/field-guide/Databricks_Enterprise_AI_Field_Guide.docx).

## Key ideas
- **Five qualification outcomes:** agentic AI, natural-language analytics, conventional data/ML, a standard application pattern, or not ready yet.
- **Readiness scorecard:** seven dimensions scored 0 to 2; 12 to 14 ready, 7 to 11 qualify further, 0 to 6 not ready.
- **Six ordered architecture decisions** guided by a *least autonomy* rule, and a nine-layer reference architecture.
- **Production readiness:** seven dimensions (architecture, grounding, governance, evaluation, security, operations, human control) scored on evidence, where any zero blocks a recommendation.
- **Seven failure modes** to test on purpose: poor grounding, tool failure, permission failure, model variability, unsafe action path, degraded data quality, human escalation.

## Reference implementation
A small, framework-agnostic Python skeleton in [`reference-implementation/`](reference-implementation/). It shows where each control sits: tool registry with scoped roles, policy gate, grounding check, default-deny approval for irreversible tools, bounded retries, a latency budget log, a trace stub and an evaluation harness.

Run the tests (Python 3.9+, standard library only):

```bash
python reference-implementation/tests/test_failure_modes.py
```

## Limitations
- The tests exercise the skeleton's own control logic only. They do not test a real model, real data or any Databricks service.
- Five of the seven failure modes are covered. Model variability and degraded data quality are **not** tested.
- Grounding, identity, approval and tracing are **stubs**. Replace them with real integrations.
- No latency or cost measurements are reported, because none were taken against a real system.
- Product references were checked only to confirm the official documentation page exists and describes the capability. Confirm current behavior before relying on it.
- Identity, networking, key management and feature availability differ across AWS, Azure and GCP. Re-check per provider.

## Databricks documentation referenced
- [Develop agents](https://docs.databricks.com/aws/en/agents/)
- [Genie](https://docs.databricks.com/aws/en/genie/)
- [Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/)
- [MCP servers and agent tools](https://docs.databricks.com/aws/en/agents/mcp-tools/)
- [Agent observability and quality](https://docs.databricks.com/aws/en/mlflow3/genai/agent-observability-and-quality)
- [AI Search](https://docs.databricks.com/aws/en/ai-search/ai-search)
- [Unity Gateway](https://docs.databricks.com/aws/en/unity-gateway/)

## Feedback wanted
Where is the scoring too heavy? Which dimension is missing? Which failure modes would you add? Open an issue using the **Critique** template, or see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence
Code: [MIT](LICENSE). Documentation and diagrams: CC BY 4.0, see [LICENSE-DOCS.md](LICENSE-DOCS.md).

## Disclaimer
This is an independent, personal contribution. It is not an official Databricks resource and does not represent the views of any employer. [Add your employer's disclaimer here if required.]

## Author
Ashish Shivatare. Medium: https://medium.com/@ashish22795

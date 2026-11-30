# Enterprise AI Discovery & Architecture Field Guide
## Part 3: Production Readiness Framework (v1)

*November 2026. Conceptual and cloud-neutral. No client, dataset, or engagement is represented.*

**Purpose.** Part 1 asks whether a use case should be built. Part 2 asks how. This part asks what must be proven before it is recommended for production. A demo shows that something can work once. Production readiness shows it keeps working, safely, when conditions are worse.

## How to score
Seven dimensions, each scored 0 (not evidenced), 1 (partly evidenced), 2 (evidenced with a test or artifact). Maximum 14. A score is only as good as its evidence, so every 2 must point to something a reviewer can open.

Bands: 12 to 14 ready for a production recommendation; 7 to 11 prove the gaps first; 0 to 6 remain a POC. **Gate rule:** any dimension scored 0 blocks a production recommendation regardless of total.

| Dimension | Question that must be answered | Evidence that earns a 2 |
|---|---|---|
| 1. Architecture | Does the design match the qualified use case, with the least autonomy needed? | Decision record, layer map, rejected alternatives documented |
| 2. Grounding | Are answers tied to governed, current sources, and does the system know when it is not grounded? | Grounding check results; behavior on missing or stale data tested |
| 3. Governance | Can we prove who saw or did what, under whose identity? | Access model reviewed; audit trail demonstrated for a sample run |
| 4. Evaluation | Is quality measured against a dataset that includes bad cases, before and after changes? | Evaluation dataset, scorers, baseline and regression results |
| 5. Security | Are inputs, tools, and outputs defended against misuse (injection, over-broad access, data leakage)? | Threat review; tests for unsafe action paths and permission failures |
| 6. Operations | Are latency, cost, failure handling, monitoring, and ownership defined? | Budgets, alerting, incident owner, degraded-mode behavior tested |
| 7. Human control | Where does a person approve, override, or take over, and is it usable? | Escalation path tested end to end; named accountable owner |

## Failure modes every candidate must be tested against
1. **Poor grounding:** relevant source missing or retrieval returns the wrong content. Expected: abstain or escalate, not guess.
2. **Tool failure:** a tool times out or errors. Expected: bounded retry, clear failure message, no silent partial action.
3. **Permission failure:** the user lacks access. Expected: deny and log, never fall back to a broader identity.
4. **Model variability:** same input, varied outputs. Expected: variance measured against the evaluation set and within an agreed tolerance.
5. **Unsafe action path:** the model proposes an irreversible action. Expected: approval gate holds; default deny.
6. **Degraded data quality:** stale or malformed source data. Expected: detected and surfaced, not hidden.
7. **Human escalation:** the case exceeds the system's authority. Expected: routed to a named person with context, and the handoff works.

## Latency and cost analysis
Define a latency budget per step and a cost ceiling per request before launch. Measure the median and the tail, because users experience the tail. Each added autonomy step (see least autonomy) adds both. If the budget is missed, reduce autonomy before optimizing.

## Architecture Decision Records
Record each significant decision with context, options considered, the choice, why, and the consequences accepted. Keep rejected alternatives; they are the most reusable part. See `nov_03_adr_templates.md`.

## Reference docs (confirm current behavior before relying on them)
- Agent observability and quality (tracing, evaluation, monitoring): https://docs.databricks.com/aws/en/mlflow3/genai/agent-observability-and-quality
- Develop agents: https://docs.databricks.com/aws/en/agents/
- Unity Catalog governance: https://docs.databricks.com/aws/en/data-governance/unity-catalog/
- MCP servers and tools: https://docs.databricks.com/aws/en/agents/mcp-tools/

**Cloud note.** Identity, networking, key management, and regional feature availability differ across AWS, Azure, and GCP. Security and Operations scores should be re-checked per provider.

*Product references verified only at the level of "official documentation page exists and describes the capability."*

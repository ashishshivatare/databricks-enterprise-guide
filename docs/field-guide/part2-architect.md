# Enterprise AI Discovery & Architecture Field Guide
## Part 2: Architecture Decision Framework, Enterprise Agent Reference Architecture, Patterns & Anti-patterns (v1)

*October 2026. Conceptual, cloud-neutral. No client, dataset, or engagement is represented.*

---

## How this connects to Part 1

Part 1 (September) answers "should this be built, and in what form?" This part answers the next question: once a use case is qualified as Genie/NL analytics or Agentic AI, which architecture choices follow, and what trade-offs come with them? The Readiness Scorecard's seven dimensions become the inputs to every decision below.

---

## Part A: Architecture Decision Framework

The framework does not prescribe one "correct" stack. It shows how each qualification answer pushes a design decision in a direction, and what you give up by going the other way.

| Qualification signal (from Part 1) | Architecture decision it drives | Leans toward | Trade-off to accept |
|---|---|---|---|
| Question only, no actions | Interaction surface | Governed natural-language analytics over curated data | Less flexibility than a custom agent, far less to govern |
| Multi-step reasoning with tools | Orchestration | A custom agent with explicit tool boundaries | More surface area to test, trace, and secure |
| Semantics are weak or contested | Grounding | Fix the semantic layer first, then ground the agent on it | Delays the build, avoids confident wrong answers |
| Unstructured sources matter | Retrieval | Governed retrieval index over documents, synced from source | Index freshness and chunking quality become your problem |
| Actions write to other systems | Tool and permission model | Narrow, scoped tools; per-user or per-agent identity | Each new action needs its own review |
| Sub-second latency needed | Execution pattern | Deterministic application logic, model only where truly needed | Less "intelligent" feel, more reliability |
| High consequence if wrong | Human authority | Approval step before any irreversible action | Slower throughput, defensible audit trail |
| Success must be measured | Evaluation and observability | Trace every run; evaluate against a curated dataset before and after changes | Upfront effort building the evaluation set |

### Six decisions, in order

1. **Interaction surface.** Question-answering, or acting? Decide this first, because it removes most of the later complexity if the answer is "question-answering."
2. **Grounding source.** Structured governed tables, a metrics/semantic layer, unstructured retrieval, or a combination. Name the single source of truth for each kind of question.
3. **Orchestration depth.** Single model call, fixed workflow, or autonomous multi-step agent. Choose the least autonomous option that meets the need.
4. **Tools and permissions.** List every action the system can take. Each one gets a scope, an identity, and a failure behavior.
5. **Human authority.** Define which actions require approval, which are reversible, and who is accountable.
6. **Evaluation and operations.** Decide how quality is measured before launch and how regressions are caught after.

### The "least autonomy" rule

Pick the lowest level of autonomy that satisfies the outcome. Every step up (single call, then workflow, then autonomous agent) multiplies the behaviors you must test and the ways the system can surprise you.

---

## Part B: Enterprise Agent Reference Architecture

Nine layers, read bottom to top. Each layer has one job and one question it must answer.

| Layer | Job | Question it must answer |
|---|---|---|
| 1. Data | Governed, fresh, owned sources | Who owns this, and is it trustworthy enough? |
| 2. Semantics | Shared definitions of metrics and entities | What does the business mean by these words? |
| 3. Agent / orchestration | Reasoning and sequencing | How much autonomy does this task actually need? |
| 4. Tools / actions | Reads and writes into other systems | What can it do, and with whose identity? |
| 5. Governance | Access control, lineage, audit | Can I prove who saw or did what? |
| 6. Evaluation | Measured quality against a dataset | How do I know a change made it better? |
| 7. Observability | Traces of every step | When it fails, can I see why? |
| 8. Human authority | Approval, override, escalation | Where does a person stay in control? |
| 9. Operations | Cost, latency, incidents, change management | Who is on the hook when it breaks? |

Design rule: a layer you skip does not disappear. It becomes a hidden assumption that fails in production.

### Where Databricks capabilities map (reference links)

These links point to official documentation for the capability areas the layers rely on. This guide keeps the architecture conceptual; confirm current product behavior and availability in the docs before committing a design.

- Governance, access control, lineage, audit: [What is Unity Catalog?](https://docs.databricks.com/aws/en/data-governance/unity-catalog/)
- Natural-language analytics over governed data: [Genie](https://docs.databricks.com/aws/en/genie/)
- Building, deploying, and governing agents: [Develop agents on Databricks](https://docs.databricks.com/aws/en/agents/)
- Tools and MCP connectivity: [MCP servers and agent tools](https://docs.databricks.com/aws/en/agents/mcp-tools/)
- Retrieval over unstructured data: [AI Search](https://docs.databricks.com/aws/en/ai-search/ai-search)
- Tracing, evaluation, monitoring: [Agent observability and quality](https://docs.databricks.com/aws/en/mlflow3/genai/agent-observability-and-quality)
- Governing model and tool access, guardrails, usage tracking: [Unity Gateway](https://docs.databricks.com/aws/en/unity-gateway/)

**Cloud note:** the layers are provider-neutral. Identity federation, networking and private connectivity, key management, and regional availability of specific features differ across AWS, Azure, and GCP. Flag these early in any real design and check the provider-specific documentation (the docs site offers AWS, Azure, and GCP versions of each page).

---

## Part C: Patterns & Anti-patterns

### Three patterns

**Pattern 1: Governed analytics first, agent later.**
Start with natural-language analytics over a curated, governed semantic layer. Add an agent only when a real multi-step or action requirement appears. *Why it works:* you earn trust with a smaller surface area and reuse the same semantics later.

**Pattern 2: Narrow tools with scoped identity.**
Give the agent a small set of single-purpose tools, each running with the requesting user's permissions or a tightly scoped service identity. *Why it works:* the blast radius of any mistake is bounded by the tool, not by the model.

**Pattern 3: Evaluate before you ship, trace after.**
Build an evaluation dataset from realistic cases (including bad ones) before launch. Trace every production run and feed failures back into the dataset. *Why it works:* quality becomes a measured loop instead of an opinion.

### Three anti-patterns

**Anti-pattern 1: The agent for everything.**
Using an autonomous agent for a lookup or a deterministic rule. *Warning signs:* demos that are impressive but slow, outputs that vary run to run. *Better alternative:* governed NL analytics or ordinary application logic.

**Anti-pattern 2: Grounding on raw tables.**
Pointing a model at undocumented tables and hoping it infers meaning. *Warning signs:* fluent answers that disagree across teams. *Better alternative:* agree definitions in a semantic layer first, then ground on it.

**Anti-pattern 3: The permissive service account.**
One broad identity behind every tool call, so the agent can reach anything its owner can. *Warning signs:* nobody can say who saw what; access reviews are hard. *Better alternative:* per-user or narrowly scoped identity per tool, with audit.

---

*Part of the Enterprise AI Discovery & Architecture Field Guide. Product references verified only at the level of "official documentation page exists and describes the capability"; confirm details before relying on them.*

# Enterprise AI Discovery & Architecture Field Guide
## Part 1: Use-Case Qualification Framework, Discovery Question Bank & Readiness Scorecard (v1)

*September 2026*

---

## Why this exists

Most enterprise AI initiatives don't fail in the build. They fail in the framing, months earlier, when an interesting idea gets waved through into a project before anyone has tested whether it's actually the right shape of problem for AI, let alone for an agent. The cost of that mistake is rarely visible at the point it's made. It shows up later, as a stalled pilot, a model nobody trusts, or an agent that technically works but that no one is willing to give real authority to.

This framework exists to slow that moment down. It gives a repeatable way to qualify a business problem before architecture work starts: what kind of solution actually fits, what has to be true for it to succeed, and when the honest answer is "not yet." It's built from patterns seen repeatedly across enterprise AI discovery conversations, generalized and anonymized. No client, dataset, or specific engagement is represented here.

---

## Part A: Use-Case Qualification Framework

### The question underneath the question

The instinct in most discovery conversations is to ask "can AI do this?" The honest answer to that question is almost always yes, in some form. That's exactly why it's the wrong question. The question that actually matters is: **should this be built now, and in what form?**

This framework routes a business problem toward one of five outcomes:

1. **Agentic AI**: multi-step reasoning, tool use, and the ability to take action, with defined guardrails.
2. **Genie / natural-language analytics**: question-answering over governed structured data, no actions taken.
3. **Conventional data/AI**: traditional machine learning, batch analytics, or dashboards.
4. **Standard application pattern**: deterministic, rules-based automation. Often the right answer, and often overlooked because it isn't exciting.
5. **Not ready yet**: a foundational gap (data, governance, or clarity of outcome) needs to close before any of the above make sense.

### Eight dimensions to test

**1. Nature of the ask.** Is the user asking a question, or asking for something to happen? Explaining or reporting usually points toward Genie or a dashboard. Taking action on the user's behalf is agent territory, but only once the next several dimensions check out.

**2. Decision complexity.** A single-step lookup ("what were sales last quarter in this region") is well served by natural-language analytics. Multi-step reasoning across several sources or tools, with branching logic, is where an agent starts to earn its complexity.

**3. Data readiness.** Is the underlying data already governed, reasonably fresh, and consistent? Ungoverned or inconsistent data undermines any AI approach, not just the agentic ones, but it's the dimension teams skip fastest under time pressure.

**4. Semantic grounding.** Does a shared vocabulary already exist, business terms mapped to fields, metrics with one agreed definition, so a model has something solid to reason against? Without this, an agent isn't reasoning over your business. It's guessing over your tables.

**5. Action and permission surface.** If the solution needs to write, transact, or trigger something downstream, are those systems API-accessible, and does a permission model exist that can be enforced per user or per agent? An agent that can technically call an API but has no scoped permission model is a liability, not a feature.

**6. Latency and interaction pattern.** Can the business process tolerate a few seconds of reasoning latency, or does it need a sub-second response? Agents reason; reasoning takes time. Processes that genuinely need instant response are usually better served by conventional application logic.

**7. Human oversight requirement.** How much of the loop has to stay human-controlled, given what's at stake if the system gets it wrong? An informational answer and a financial transaction carry very different oversight requirements, even if the underlying technology looks similar.

**8. Measurable outcome.** Is there a way to define "good" for this use case before building starts, ideally as a business metric rather than a technical one? "Give us AI for this" is not a measurable outcome. "Reduce time-to-resolution on this workflow by X" is.

### Decision heuristics

- A question over governed structured data, with no actions required and tolerance for a short compute delay: **Genie / NL analytics.**
- Multi-step reasoning, tool calls, and defined guardrails, with data and semantics already in place: **Agentic AI.**
- Well-understood, deterministic logic with no real ambiguity: **standard application pattern.** Skip AI. It will only make this slower and less predictable.
- A prediction, classification, or forecasting problem over historical data, without a reasoning or action component: **conventional ML.**
- Ungoverned data, undefined semantics, or no way to measure success: **not ready.** The right next step is closing that gap, not scoping an AI project around it.

### The pattern to watch for

Teams reach for "an agent" because it's the exciting label, not because the problem actually needs multi-step reasoning and autonomous action. Most of the time, the underlying need is a well-grounded natural-language query interface, or a scheduled job that was never going to need a model at all. Qualification exists to catch that before it becomes six months of engineering effort aimed at the wrong target.

---

## Part B: Discovery Question Bank

Grouped by the same dimensions as the qualification framework, so a discovery conversation can move directly from questions to a qualification outcome.

**Business outcome**
- What decision or action changes if this works? Who takes that action today, and how?
- What does success look like as a business metric, not a technical one?
- What's the cost of a wrong answer or a wrong action here, and who absorbs it?

**Data readiness**
- Where does the underlying data live today, and is it already in a governed catalog?
- How fresh does the data need to be for this to be useful: real-time, daily, weekly?
- Has this data been used reliably for reporting or analytics before, or would this be its first serious use?

**Semantic grounding**
- Do the business terms this use case depends on (for example, "active customer" or "at-risk account") have one agreed definition today, or several competing ones across teams?
- Is there an existing metrics layer, glossary, or semantic model this could be grounded in?

**Decision / action requirement**
- Is the system expected to answer a question, recommend an action, or take the action itself?
- If it takes an action, what system does that action land in, and does a usable API exist for it today?

**Integration**
- What systems would this need to read from or write to, beyond the lakehouse?
- Are those systems already integrated with the platform, or would this require new integration work first?

**Security and governance**
- Who should specifically not be able to see this data or trigger this action?
- Does the correct answer change depending on who's asking? If so, is that enforceable at the row or column level today?

**Latency and reliability**
- How much time can a user or downstream system reasonably wait for a response?
- If the system is wrong, slow, or unavailable, who is affected, and how badly?

**Human control**
- At what point, if any, does a human need to approve or review before an action happens?
- Is there an audit trail requirement for what the system decided and why?

**Measurable outcome**
- What would we measure ninety days after launch to know whether this was worth building?
- Who owns that measurement, and will they actually look at it?

---

## Part C: Use-Case Readiness Scorecard

A quick, structured way to score a candidate use case with a business stakeholder in under an hour, using the same dimensions as the qualification framework.

### Scoring

Score each dimension:

| Score | Meaning |
|---|---|
| **2: Green** | Clearly satisfied. No follow-up discovery needed on this dimension. |
| **1: Amber** | Partially satisfied. A defined follow-up action would close the gap. |
| **0: Red** | Not satisfied, and no near-term plan exists to close the gap. |

### Dimensions

| Dimension | Score (0-2) | Notes |
|---|---|---|
| Business outcome clarity | | |
| Data readiness & governance | | |
| Semantic grounding | | |
| Action & permission surface | | |
| Latency tolerance fit | | |
| Human oversight fit | | |
| Measurable outcome defined | | |

*(Seven dimensions, maximum score 14. The action/permission and latency dimensions can be scored as "n/a, 2 points" for use cases with no action or real-time requirement, since they don't apply.)*

### Interpretation

- **12–14: Ready to move to architecture.** Proceed to the Architecture Decision Framework.
- **7–11: Qualify further.** Targeted follow-up discovery on the specific red and amber dimensions, then re-score.
- **0–6: Not ready.** Recommend addressing the foundational data, governance, or clarity gap before scoping an AI project. This is a legitimate, useful outcome, not a failure of the discovery process.

The scorecard's real value isn't the number. It's the conversation it forces: naming, out loud and specifically, which dimension is actually the blocker, instead of letting a vague sense of "this feels early" go unexamined.

---

*Part of the Enterprise AI Discovery & Architecture Field Guide, developed from anonymized, generalized patterns observed across enterprise AI discovery engagements. No client, dataset, or specific engagement is represented in this document.*

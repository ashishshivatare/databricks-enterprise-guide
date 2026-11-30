# Architecture Decision Records and Rejected Alternatives

*Illustrative, invented-domain examples. Adapt with real evidence from your own implementation; do not publish as findings until tested.*

## ADR template
Title, status, context, options considered, decision, why, consequences accepted, evidence, owner, review date.

## ADR-001: Governed natural-language analytics before a custom agent
**Context:** the use case is question-answering over governed data; no actions required.
**Options:** (A) governed natural-language analytics; (B) custom agent with tools; (C) fixed dashboard.
**Decision:** A. **Why:** least autonomy that meets the need; smallest surface to test.
**Rejected:** B adds orchestration and tool risk with no requirement for it; C lacks flexibility users asked for.
**Consequences accepted:** less flexibility; a ceiling if actions are later required.

## ADR-002: Per-user identity for tool calls
**Options:** (A) per-user identity; (B) scoped service identity; (C) one broad service account.
**Decision:** A where supported, otherwise B. **Rejected:** C, because audit and access reviews fail.
**Consequences:** more identity plumbing; provider differences (AWS, Azure, GCP) must be resolved early.

## ADR-003: Human approval before irreversible actions
**Options:** (A) approval for all writes; (B) approval for irreversible writes only; (C) none, with rollback.
**Decision:** B. **Rejected:** C, since rollback is not guaranteed; A, since it erodes the value of automation.
**Consequences:** throughput limited on irreversible paths; approver availability becomes an operational dependency.

## ADR-004: Abstain on ungrounded answers
**Options:** (A) abstain and escalate; (B) answer with a caveat; (C) answer anyway.
**Decision:** A for high-consequence questions, B otherwise. **Rejected:** C.
**Consequences:** some questions go unanswered; measure abstention rate in evaluation.

## ADR-005: Evaluate against a dataset with known-bad cases
**Options:** (A) curated dataset with bad cases; (B) happy-path samples; (C) manual review only.
**Decision:** A. **Rejected:** B and C cannot detect regressions reliably.

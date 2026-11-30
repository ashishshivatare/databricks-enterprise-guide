"""v2 skeleton: failure handling, budgets, escalation. Stubbed, framework-agnostic.
Tests exercise THIS skeleton's control logic only, not any Databricks service."""
import time
from agent import ToolRegistry, PolicyGate, Trace, Tool, grounding_check


class Escalation(Exception):
    pass


def handle_request(registry, gate, user_roles, question, sources, tool_name=None,
                   args=None, max_retries=2, latency_budget_s=5.0, approver=lambda t, a: False):
    trace = Trace()
    start = time.time()
    # 1. Grounding: abstain/escalate rather than guess
    if not grounding_check(question, sources):
        trace.log("ungrounded")
        return {"status": "escalated", "reason": "ungrounded", "trace": trace}
    if tool_name is None:
        return {"status": "ok", "answer": "grounded answer (stub)", "trace": trace}
    tool = registry.get(tool_name)
    # 2. Permission: deny, never widen identity
    if not gate.check(user_roles, tool_name):
        trace.log("denied", tool=tool_name)
        return {"status": "denied", "trace": trace}
    # 3. Unsafe action path: default-deny approval
    if tool.irreversible and not approver(tool, args or {}):
        trace.log("approval_required", tool=tool_name)
        return {"status": "pending_approval", "trace": trace}
    # 4. Tool failure: bounded retry, no silent partial action
    for attempt in range(max_retries + 1):
        try:
            result = tool.fn(**(args or {}))
            trace.log("tool_ok", attempt=attempt)
            break
        except Exception as e:
            trace.log("tool_error", attempt=attempt, error=str(e))
    else:
        return {"status": "failed", "reason": "tool_failure", "trace": trace}
    # 5. Latency budget
    elapsed = time.time() - start
    trace.log("latency", seconds=elapsed)
    if elapsed > latency_budget_s:
        trace.log("budget_exceeded")
    return {"status": "ok", "result": result, "trace": trace}

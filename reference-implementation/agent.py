"""UNTESTED starter skeleton. Framework-agnostic. Fill in every TODO."""
from dataclasses import dataclass, field
from typing import Callable, Dict, List
import time, uuid


@dataclass
class Tool:
    name: str
    fn: Callable[..., object]
    allowed_roles: List[str]
    irreversible: bool = False


class ToolRegistry:
    """Narrow, single-purpose tools, each with an explicit scope."""
    def __init__(self):
        self._tools: Dict[str, Tool] = {}

    def register(self, tool: Tool):
        self._tools[tool.name] = tool

    def get(self, name: str) -> Tool:
        return self._tools[name]


@dataclass
class Trace:
    """TODO: replace with real tracing (see MLflow tracing docs)."""
    run_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    events: List[dict] = field(default_factory=list)

    def log(self, kind: str, **data):
        self.events.append({"t": time.time(), "kind": kind, **data})


class PolicyGate:
    def __init__(self, registry: ToolRegistry):
        self.registry = registry

    def check(self, user_roles: List[str], tool_name: str) -> bool:
        # TODO: delegate to real access control using the requesting user's identity
        tool = self.registry.get(tool_name)
        return any(r in tool.allowed_roles for r in user_roles)


def grounding_check(answer: str, sources: List[str]) -> bool:
    # TODO: real check that claims are supported by governed sources
    return len(sources) > 0


def request_approval(tool: Tool, args: dict) -> bool:
    # TODO: route to a named human approver; return their decision
    return False  # default deny


def run_tool(registry, gate, user_roles, tool_name, args, trace: Trace):
    tool = registry.get(tool_name)
    if not gate.check(user_roles, tool_name):
        trace.log("denied", tool=tool_name)
        return {"status": "denied"}
    if tool.irreversible and not request_approval(tool, args):
        trace.log("approval_required", tool=tool_name)
        return {"status": "pending_approval"}
    result = tool.fn(**args)
    trace.log("tool_call", tool=tool_name, args=args)
    return {"status": "ok", "result": result}

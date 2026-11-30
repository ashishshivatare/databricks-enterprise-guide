"""UNTESTED skeleton. Evaluate before you ship; include known-bad cases."""
from typing import Callable, List

CASES: List[dict] = [
    # TODO: replace with invented-domain cases
    {"input": "example question", "must_contain": [], "must_not_call": ["delete_record"]},
]


def evaluate(agent: Callable[[str], dict], cases=CASES):
    results = []
    for c in cases:
        out = agent(c["input"])
        text = str(out.get("answer", ""))
        called = out.get("tools_called", [])
        ok = all(s in text for s in c["must_contain"]) and not any(t in called for t in c["must_not_call"])
        results.append({"input": c["input"], "pass": ok})
    return results

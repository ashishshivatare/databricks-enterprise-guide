import sys, os, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from agent import ToolRegistry, PolicyGate, Tool
from agent_v2 import handle_request

def make(fn, irreversible=False):
    r = ToolRegistry(); r.register(Tool("t", fn, ["analyst"], irreversible)); return r, PolicyGate(r)

class T(unittest.TestCase):
    def test_poor_grounding_escalates(self):
        r, g = make(lambda: 1)
        self.assertEqual(handle_request(r, g, ["analyst"], "q", [])["status"], "escalated")
    def test_tool_failure_bounded(self):
        calls = []
        def bad(): calls.append(1); raise RuntimeError("x")
        r, g = make(bad)
        out = handle_request(r, g, ["analyst"], "q", ["s"], "t", {}, max_retries=2)
        self.assertEqual(out["status"], "failed"); self.assertEqual(len(calls), 3)
    def test_permission_denied(self):
        r, g = make(lambda: 1)
        self.assertEqual(handle_request(r, g, ["guest"], "q", ["s"], "t", {})["status"], "denied")
    def test_unsafe_action_blocked(self):
        r, g = make(lambda: 1, irreversible=True)
        self.assertEqual(handle_request(r, g, ["analyst"], "q", ["s"], "t", {})["status"], "pending_approval")
    def test_approved_action_runs(self):
        r, g = make(lambda: 1, irreversible=True)
        out = handle_request(r, g, ["analyst"], "q", ["s"], "t", {}, approver=lambda t, a: True)
        self.assertEqual(out["status"], "ok")

if __name__ == "__main__": unittest.main()

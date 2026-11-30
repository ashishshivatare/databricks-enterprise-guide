# Contributing and critique

The most valuable contribution is critique from real projects.

## Useful feedback
- Where did the framework fail or feel too heavy when you applied it?
- Is a qualification or readiness dimension missing?
- Which failure modes should be added?
- Where are the Databricks references out of date or wrong?
- Can you implement a stubbed control (grounding check, approval, tracing) against a real service and share what you learned?

## How
1. Open an issue with the **Critique** template, or a pull request for small fixes.
2. For code changes, run `python reference-implementation/tests/test_failure_modes.py` before submitting.
3. Do not include client names, data or confidential material. Use invented examples.

## Credit
Substantial critique will be credited in the changelog unless you prefer otherwise.

# Engineering

Translate the request into an observable acceptance condition. Follow the path from caller to state or external boundary. Inspect current changes before editing. For an audit only, report reproducible findings ordered by impact.

Choose the smallest complete solution. Reuse a project helper, native capability or installed dependency if it fits. Add a new layer only if a concrete requirement needs it. Preserve existing work, public contracts and explicit technology choices. Avoid unrelated cleanup. Keep a test or check for each risky boundary.

For a bug, reproduce the symptom when practical. For example, on “save shows success but nothing changes”, inspect the request, server outcome, persisted record and reload. Test rejection too. Optimistic UI needs recovery. A success toast, mocked response or passing build cannot establish persistence.

Verify changed behavior and one plausible regression using project commands. Run broader checks when impact warrants it. Inspect the final diff for dead branches, new suppression, secrets, weakened tests, placeholder success, data loss and unrelated changes. Never turn off a failing check to claim a pass. Separate observed pre-existing failures from new ones. Keep logs short unless diagnosing a failure. Report evidence, remaining risk and any blocked live check.

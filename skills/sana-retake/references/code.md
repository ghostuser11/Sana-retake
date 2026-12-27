# Engineering

Translate the request into an observable acceptance condition. Follow the path from caller to state or external boundary. Inspect current changes before editing. For an audit only, report reproducible findings ordered by impact.

Choose the smallest complete solution. Reuse a project helper, native capability or installed dependency if it fits. Add a new layer only if a concrete requirement needs it. Preserve existing work, public contracts and explicit technology choices. Avoid unrelated cleanup. Keep a test or check for each risky boundary.

For a bug, reproduce the symptom when practical. For example, on “save shows success but nothing changes”, inspect the request, server outcome, persisted record and reload. Test rejection too. Optimistic UI needs recovery. A success toast, mocked response or passing build cannot establish persistence.

Verify changed behavior and one plausible regression using project commands. Run broader checks when impact warrants it. Inspect the final diff for dead branches, new suppression, secrets, weakened tests, placeholder success, data loss and unrelated changes. Never turn off a failing check to claim a pass. Separate observed pre-existing failures from new ones. Keep logs short unless diagnosing a failure. Report evidence, remaining risk and any blocked live check.

## Scale verification to risk

Use the closest failing test, direct caller and relevant diff first. For larger reviews use `node "<skill>/scripts/run.mjs" changes` in the project to list changed files and possible review sites. It does not run project code. Treat matches as leads. Inspect new files, confirm each finding in context, and expand beyond the capped list if needed.

| Change | Evidence |
| --- | --- |
| Service or storage | Trace who may read and write, try denial and a retry with isolated data. Verify a fresh read. |
| Migration | Rehearse on a copy. Compare identity, totals, duplicates and rollback before a live operation. |
| React | Compare the same input before and after. Distinguish render churn, waiting for data and heavy layout. |
| Dependency | Check actual imports, lockfile, platform and clean build. Keep mock data out of a real success path. |
| Release | Test the distributed artifact and one representative failure. Publish only to an authorized destination. |

Preserve tool status with concise output. For repeating failures keep the first actionable trace and the final result. Reopen raw output to resolve uncertainty. For reviews, lead with risk, reproduction and location. Distinguish data loss and broken primary flows from optional simplifications.

# Before and after

Use the user's scope. An audit, question or comparison alone does not authorize changes or deployment. For an authorized improvement, work on a reversible copy or preserve the current diff. Keep private data, keys and customer actions out of fixtures, reports and releases.

1. Identify the actual version in use. Check for overrides, packaged builds and local changes. Define what the user should observe and what must stay unchanged.
2. Before editing, record the same inputs, settings and expected outcome for both runs. Include a normal case, a failure, recovery and a nearby regression risk. If the original cannot be run, name the evidence available. Never invent a baseline.
3. Follow the affected path end to end. Use the relevant tools and specialist guides only where they add evidence. At maximum depth, check boundaries between components, timing, duplicate actions, cancellation, permissions and persistence where applicable. Exercise the actual deliverable, with isolated test data. Respect the user's limits on changes and external actions.
4. Repeat the checks on the candidate. Compare UI screenshots at matching sizes and states. Inspect the visible text, layout and primary action. For media compare the same timecodes, audio and decoded output. For performance compare repeated measurements with the same workload. For prose check specific claims, examples and audience fit.
5. Resolve discrepancies, rerun and keep useful regression checks. If you add a check, run it on both versions or report it separately. Do not remove a failure to improve a score.
6. Report the user impact first, then the evidence and remaining gaps. Separate test cases from unique defects, simulated behavior from live results, and a prepared candidate from a deployed change. Never equate a targeted pass rate with overall quality or infer that the skill alone caused a difference.

Keep routine evidence short. For a requested comparison include a compact before/after table and links to reproducible checks or paired artifacts. Omit unrelated guides and raw logs.

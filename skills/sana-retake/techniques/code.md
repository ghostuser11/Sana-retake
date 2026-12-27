# Code

## Complexity audit

_audit overengineering аудит_

Trace one real operation across layers. Flag pass-through wrappers only after checking validation, telemetry and compatibility. Rank by observed maintenance cost.

## Debt ledger

_debt техдолг_

Record a symptom, affected caller, evidence and smallest repair. Separate required work from optional cleanup. Verify that each proposal eliminates a real failure or repeated step.

## Measured improvement

_gain benchmark выигрыш_

Use identical input and environment before and after. Measure latency, dependencies or moved code separately. Keep evidence of regressions beside gains.

## Explain a tradeoff

_tradeoff варианты_

Present the smallest complete change, the next credible alternative and the precise trigger to switch. Test the recommendation against an existing constraint.

## Review a diff

_review diff ревью_

Follow changed values to their users. Find a counterexample with file, line and consequence. Distinguish observations from hypotheses and leave review-only work untouched.

## Task to patch

_pull request задача_

Map acceptance criteria to affected files and checks. Keep unrelated edits out. Verify the proposed diff and only publish to the authorized target when requested.

## Simplify without losing behavior

_ponytail simplify refactor рефакторинг упрощение_

Try the project primitive, then the platform, then an existing dependency. Remove speculative options. Verify callers, error paths and test fixtures still agree.

## Spot generated filler

_anti slop antislop fake stub заглушка мусор слоп_

Trace success messages, demo data and hardcoded counters to their source. Replace only unsupported claims or inert behavior. Show a real failure path and its recovery.

## React performance

_react performance оптимизация реакта_

Measure the interaction before adding memoization. Trace repeated requests, broad state subscriptions and avoidable client work. Compare the same production interaction after the fix.

## Context economy

_token saver rtk токены контекст_

Start with changed paths and narrow symbol searches. Keep exit code and first actionable failure from long logs. Expand raw evidence when ambiguous. Reuse results only while inputs match.

## Guard a data boundary

_backend api сервер база данных авторизация_

Follow identity and ownership from request to write and readback. Exercise valid, unauthorized and duplicate requests with test data. Verify failure leaves state intact.

## Regression first

_bug debug test ошибка баг тесты қате_

Reproduce on the smallest fixture. Confirm the check fails before the change and succeeds after. Keep a neighboring behavior as a control.

## Release evidence

_release deploy релиз выпуск_

Compare baseline and final checks. Verify the packaged artifact in a clean directory. Report blocked live dependencies separately and never treat an unexecuted check as passing.

## Safe migration

_database migration sql миграция_

Check row counts, unique keys and fallback strategy in an isolated copy. Exercise a repeated run and validate invariants before an authorized rollout.

## Trace false success

_fake save сохранено сохранен сохраняется пусто ошибка ошибке сервер сервера failure success_

Compare client state, request status, committed storage and fresh load. Force rejection in a fixture and confirm no success state survives.

## Compress evidence

_logs context tokens логи токены_

Keep the command, exit code and first distinct failing location. Deduplicate repeated traces locally. Retrieve surrounding lines for a diagnosis and never truncate away the final failure.

## Project dependencies

_dependency install зависимости пакет_

Inspect the lockfile and actual imports before adding a package. Prefer an installed primitive. Verify clean installation and report any required platform tool.

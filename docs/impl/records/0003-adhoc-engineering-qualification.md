# Engineering qualification design

## Work contract

Extend the HSN Kit specification with the owner's choice of Option B, a shared qualification
workflow and four engineering test profiles. Keep constellation, terminal and partner identities
replaceable. Preserve approved release evidence, avoid business discovery and do not implement
product code.

In the subsequent scope review the owner chose Option A for sequencing. Preserve the scientific
programme first and ensure delayed product measurements cannot block work that uses reference data.
This decision concerns the order of work. The shared qualification design remains in scope.

## Implementation and decisions

The owner selected the shared workflow in the
[design brief](../../designs/engineering-qualification.md).
[C16](../../design/spec.md#c16---engineering-qualification-and-production-readiness) defines how a
build change leads to specific retests, review or proposed evidence reuse. The four profiles cover
switching, local assembly, stability in motion and timing and positioning. They can be combined
across programmes.

Versioned profiles separate display names from identity. Changing partners requires a review of
rights and interface claims. The source acquisition rules retain the minimum polling interval and
suspension history. Keep the scientific vector citation in the
[design index](../../design/README.md#orbit-reference-vectors).

Keep C16 separate from first-release acceptance. The exercise for two engineers follows the
scientific work. The proposed date in the brief does not set the schedule. No pilot results or time
savings are claimed.

The [scientific foundation](../../design/spec.md#scientific-foundation) uses the existing
`audit-sizing` checkpoint. Its prerequisites already cover the three engines and F1-F5. Keep the
registry order and all existing dependencies. Use F5 to prioritise service interruption
measurements. Test the [later comparison](../../design/spec.md#when-measurements-arrive) with
synthetic traces so missing terminal and production data block only claims that depend on them.
Required references, permissions, benchmarks, engine runs and human decisions still apply.

## Discovered work

None.

## Acceptance evidence

Status: open.

The design and plan are ready for owner review. Evidence is under `$DATA_DIR/office-hours/0003/`.

| Check | Result |
| --- | --- |
| Scope comparison against `5ebc74f` | The reference experiments and first-release acceptance section are unchanged. The spec and plan contain none of the specific commercial names checked. |
| Plan inspection and `make plan-status` | All 11 new task briefs resolve. All reach the C16 audit and depend on setup. No new task is a prerequisite for `approve-release`. |
| Sequencing revision, `science-first/check.py` | All 96 briefs resolve. Lanes, task order, statuses, prerequisites, registry, F1-F5 and the release acceptance matrix match the pre-revision copies. Checked the F5 switch boundary and profile D residual arithmetic. These are design checks only. |
| `make lint-md`, `make lint-spec-plan` | Passed formatting, links, registry, plan, research and record checks. |
| `make ci-task`, `make ci`, `git diff --check` | Passed. The prose selector skipped pytest and services. The broader local run passed 304 tests. |
| Skips | No code, storage or privilege changes. No integration, heavy, engine, hardware or live checks, `make ci-full`, `make quality` or group release run. The pilot and qualification audits are future work. |

## Task review

No planned code change required a code task review. The independent office-hours review of the
design brief passed in round 2 (9/10). See `review/round-1.json` and `review/round-2.json`. The
reviewer confirmed the fix requiring an authorised lead to record the scoped decision. Two minor
wording notes remain in the brief. C16 names the geostationary terminal explicitly and distinguishes
the interrupted synchronisation input from the running independent instrument. The brief review
predates the sequencing decision and does not cover the subsequent changes to the spec and plan.

## Handoff

The plan grew from 85 tasks (74 agent, 11 human) at `5ebc74f` to 96 (84 agent, 12 human). The 11
additions implement the requested scope of planned capability 23, including the human
`review-qualification-pilot` and two independent audits. None came from discovered work. The
subsequent sequencing revision kept 96 tasks (84 agent, 12 human) and refined eight task
descriptions.

Keep `personalize-template-project` open for the remaining steering evidence and owner approval of
setup and task order. The detailed C16 draft also needs an owner decision before implementation. No
product work, external action or publication was undertaken.

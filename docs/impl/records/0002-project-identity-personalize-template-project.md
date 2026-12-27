# HSN Kit identity and first product plan

## Work contract

```text
#### personalize-template-project

Adapt this checkout to the approved product and generate a reviewable first implementation plan.

- Serves: `project-identity` -- [Project identity](../design/spec.md#project-identity)
- Agent status: HUMAN-GATED
- Dependencies: Owner-approved spec, repository identity, workflow preferences and an independent
  reviewer. The agent proposes layout and steering changes and prepares the plan for sign-off.
- Group audit: Use a fresh reviewer with a different model or reasoning effort for the two
  [closing checks](../guide/delivery.md#independent-group-audits) on the whole setup.
- User-visible outcome: The installed package and commands use the project's identity. A fresh
  contributor can follow the approved plan from the first ready task through release audits.
- Scope boundary: Customize packaging, layout, rules and workflows. Generate product tasks only.
  Preserve the approved requirements and quality gates. Do not implement the product.
- Data and artifact paths: `src/`, `tests/`, `pyproject.toml`, `uv.lock`, `Makefile`, `make/`,
  `scripts/`, `.github/`, `README.md`, `AGENTS.md`, tool adapters and `docs/`.
- Execution path: Follow [customization](../guide/project-start.md#customize-the-project) and
  [plan generation](../guide/project-start.md#generate-the-plan). Verify names, move imports,
  align commands and tests, update guidance and add registry rows with their full task groups.
  Keep product work waiting on this task until acceptance.
- Acceptance gates: Check the installed import, both commands, build and active links. Independently
  trace spec to plan and inspect the actual customization diff and tests. Resolve findings and get
  owner approval of identity, steering, layout and task order. Follow the
  [completion transition](../guide/planning-workflow.md#completion-transition). Confirm the first
  ready product work with `make plan-status`, pass `make ci` and `make quality`. Keep this task
  open if a gate fails.
- Documentation target: Index `current/product-core.md` under [Areas](current.md#areas) and link it
  from the identity registry row. Update the [spec](../design/spec.md), this plan and contributor
  guidance to match the new project.
```

## Failure cases

- Order and time. The identity is stateless. Check both installed entry points in either order by
  name, independent of the order in distribution metadata. Use the installed command tests. Check
  priority in both lanes before and after a simulated handoff.
- Recovery. A source checkout without distribution metadata must retain its package name and return
  the fallback version (existing metadata test). Rebuild, inspect both archives and check a clean
  wheel install so stale editable scripts cannot conceal a packaging error.
- Bad input. Missing subcommands must return status 2 and name the new command in usage. A missing
  plan task must fail with a diagnostic. Check the CLI and installed commands.
- Scale. No new batch, history or service. Use the plan integrity and summary checks on the complete
  task graph.
- Installed typing. Reviewers found that external consumers see `Any` without a package marker.
  Check `project_info()` as `ProjectInfo` and its version as `str` in a strict mypy consumer outside
  the checkout, then repeat against the built wheel.

## Implementation and decisions

Baseline `09796147c46cbd9d316bd494c29fd99a63a255fb`. Clean tree. The initial plan had one human
task, zero agent tasks. The approved revision 10 digest matches record 0001. The Git origin and
GitHub metadata agree on `volod/hsn-kit`. The owner replied "I confirm the proposed names and
workflow preferences" to HSN Kit, `hsn-kit`, `hsn_kit`, `hsn-kit` and `hsn-kit-plan`, the ASCII
GitHub description and retaining Make gates, local checks and builds, commands, results, independent
verdicts and separate approval of external actions. Approval of the reviewed layout, steering and
task order remains separate.

The package move keeps the typed API, diagnostic behavior, Make targets and all quality checks.
Shell functions retain the required `apy_` prefix. CI uses the same locked Make bootstrap on Python
3.12 and 3.13. The local uv version wrote lock revision 3 in place of 5. The external package
records are identical. No new dependency or product module was added.

[Product core](../current/product-core.md) describes the installed interface. The
[architecture](../../design/spec.md#repository-boundaries) and
[agent rules](../../../AGENTS.md#hsn-kit-boundaries) allocate future schemas, migrations, runners
and browser tests to the tasks that first use them. Only the existing Python package moved. All
three pre-existing registry rows remain shipped. No product capability ships here.

### Review map

The 84 product tasks below come from the approved first release. These are planned requirements, not
findings. The five shared groups cover scenario and evidence contracts, reference profiles, run
lifecycle, the common workload ledger and final release verification. The other 14 cover C01-C06 and
C08-C15. Regional work (C07) and the four physical milestones stay deferred. The [plan](../plan.md)
gives the exact cross-lane prerequisites and test procedures. The last ID in each row owns both
verdicts. Independent spec reviews precede the final quality check in larger groups.

| Capability and acceptance example | Task IDs in dependency order within the group |
| --- | --- |
| `scenario-contracts` - Equivalent drafts hash alike, invalid fields fail before scheduling and prior revisions survive conversion | `define-draft`, `freeze-revision`, `version-manifest`, `score-claims`, `audit-contracts-spec`, `audit-contracts` |
| `reference-profiles` - Frozen synthetic manifests specify expected counts, controls and resource limits before scoring | `freeze-profiles` (human), `audit-profiles` |
| `run-lifecycle` - Concurrent submits create one run, stale workers lose publication and expired inputs block replay | `create-run-store`, `guard-workspace`, `submit-run`, `publish-attempt`, `recover-results`, `audit-runs-spec`, `audit-runs` |
| `catalogue-revisions` - Two acquisitions retain one payload and lossless IDs, excluding post-cutoff data | `identify-objects`, `resolve-snapshots`, `audit-catalogue` |
| `orbital-geometry` - Near and deep vectors meet 10 m and 0.01 m/s with LEO, MEO, GEO and refined passes | `orbit-inputs`, `pin-orekit`, `freeze-orbits` (human), `propagate-orbits`, `audit-geometry-spec`, `audit-geometry` |
| `orbit-comparison` - Nonempty matched passes meet state, elevation and time limits. A two-second shift fails | `run-brahe`, `match-orbits`, `audit-orbits` |
| `point-coverage` - F1 gives 60 minutes and 55-60 under masking. Disconnected spacecraft never prove service | `merge-contacts`, `qualify-service`, `audit-points` |
| `terminal-switching` - Four F1 switches leave 3580 s. A 3 s alternative cannot complete 5 s acquisition | `apply-radio-policy`, `audit-switches` |
| `workload-ledger` - F2 freezes 1200 observations, 76800 bytes and deterministic FIFO predictions before trace inspection | `generate-demand`, `predict-fifo`, `audit-workload` |
| `monitoring-delivery` - P4 F3 gives 1140 timely and 1170 unique receipts. A hub substitution drops timely to 1139 | `link-products`, `score-receipts`, `report-p4`, `audit-monitoring` |
| `packet-simulation` - F4 native, cut, loaded and Orekit-driven runs expose actual hops, waits, link changes and receipts | `packet-contract`, `pin-hypatia`, `freeze-f4` (human), `native-f4`, `loaded-f4`, `drive-mobility`, `shift-contact`, `audit-packets-spec`, `audit-packets` |
| `iot-dimensioning` - F2 passes 60 and fails 61, F5 gives 900/700/1200/1160 and rejects device starvation | `account-queues`, `rank-populations`, `compare-policies`, `audit-sizing` |
| `scenario-inputs` - Equivalent edits agree. Two due clients fetch once and non-200 or invalid data suspend polling across restart | `stage-scenarios`, `stage-elements`, `schedule-gp`, `edit-scenario`, `audit-inputs-spec`, `audit-inputs` |
| `comparison-workspace` - R1 and R2 selections agree offline across both views. F1 exports retain 3580 s at both speeds | `inspect-results`, `link-map-globe`, `export-results`, `audit-workspace` |
| `orbital-relay-evidence` - P1 traces consecutive ISLs and recovers in 3 s. Truncation at 14 s censors recovery | `trace-relays`, `report-p1`, `audit-relays` |
| `provider-interoperability` - P2 records 2 s ready and 3 s to payload, and rejects the 5 s reverse transition | `profile-equipment`, `report-p2`, `audit-providers` |
| `shared-pnt` - P3 preserves -20 ns and 5 m for two consumers. Missing clock truth invalidates timing alone | `define-pnt`, `report-p3`, `audit-pnt` |
| `adapter-conformance` - Independent F3 reader agrees offline, P1-P4 reject unknown majors and P1/P3 bundles enforce scope | `check-adapters`, `verify-reader` (human), `exchange-bundles`, `audit-adapters` |
| `release-verification` - A second planner locates 40 F5 misses offline. Authorised replay, performance and the full release matrix pass | `authorise-sources` (human), `acquire-group` (human), `budget-host` (human), `replay-decision` (human), `measure-comparison`, `verify-release`, `clear-materials` (human), `review-release-spec`, `approve-release` (human) |

The C14 ledger and receipt bounds precede C10 scoring. The common FIFO kernel fixes the loaded F4
prediction before native trace inspection. C09 supplies the measured comparison to the C10 audit.
The workspace waits for the actual engines and ledger. Neither live acquisition nor equipment access
is part of this setup. The final software decision requires the ten
[release checks](../../design/spec.md#first-release-acceptance), including rights, portability and
performance evidence.

## Discovered work

No out-of-scope defects met the task threshold. The installed typing failure was inside the identity
contract and was fixed here.

- Dropped a possible change to the upstream owner-helper URL. The search for stale names found
  `scripts/human/helpers-sync.sh` deliberately fetching its template source. Changing it to this
  repository would remove its purpose. The earlier record preserves the old diagnostic as historical
  evidence.
- Dropped cleanup of the pre-existing ignored starter archives in `dist/`. The HSN Kit build
  produces distinct archive names, verified without consuming the old files. No current command
  failed or chose the wrong artifact. Reopen if a release step selects stale distributions.

## Acceptance evidence

Status: open.

The reviewed working tree is based on `09796147c46cbd9d316bd494c29fd99a63a255fb`. Local logs and
probes are under `$DATA_DIR/personalize/0002/`. The plan SHA-256 is
`41f9795054101d9336020392f1c0f0caa7a1c20f7a1890df985719cb9cfd62d3`. The spec SHA-256 is
`e5fae327db91608ec071a47f229eaaaaa1796f02b09903604226a9b70bda5413`. The reviewed steering SHA-256 is
`0dec096d579bbd860a05c813cc292bc92df8fee586c04f3d87c6e6fc4665a67d`.

| Check | Evidence and result |
| --- | --- |
| `make plan-task TASK=personalize-template-project`, `make plan-status` | Original task preserved. Initially one human and no agent tasks. Git origin and `gh repo view volod/hsn-kit --json name,description,url` agreed. |
| Identity regression | Six failures before the move in CLI, metadata and installed scripts. The same files and task selector passed 14 tests after the rename. The added consumer regression failed without the marker, then all five installed-command cases passed. |
| `make lock`, `make bootstrap`, `make doctor`, `make run` | Success with Python 3.12. The diagnostic is `hsn-kit 0.1.0 (hsn_kit)`. Lock, build and clean install needed a writable uv cache on retry. |
| `make build`, `.venv/bin/python "$DATA_DIR/personalize/0002/artifacts.py"` | Wheel and sdist match every Python source and marker, metadata, version and URLs. A temporary runtime-only offline wheel install passed strict external typing, public import, `hsn-kit info`, `hsn-kit-plan --root` and the task brief. Temporary environment removed. See `wheel-fixed.log`. |
| `make format`, `make lint-doc-links`, `make lint-spec-plan` | Initial old identity anchor corrected. Zero link, registry, task, research or record findings. All tracked and new files checked for ASCII. |
| `make ci-task`, `make ci`, `make quality` | Broad group run after the marker fix, 304 tests passed. Static gates passed. Quality passed at 98.98% coverage and rebuilt both archives. See `ci-task-fixed.log`, `ci-fixed.log` and `quality-fixed.log`. |
| `make ci-release` | Passed before both final verdicts. The group pass at `2026-12-27T11:02:07Z` matched tested content `08a02c1ba615d07337011aefb4f1b45e9979086ec72f845e68e4de67e5d076d9`. No service, heavy or disposable adapter cases configured. See `release-fixed.log`. |
| `.venv/bin/python "$DATA_DIR/personalize/0002/check-graph.py"` | Original contract and approved examples preserved. All product tasks wait on setup and feed the release decision. Simulated transition exposes the first agent and human tasks. Orphaning the first task fails integrity. Temporary copy removed. See `graph.log`. |
| Steering | Fresh Codex session found the canonical policy, both lane priorities, forbidden actions and correct verification commands. Checked Claude and Gemini routing files and Cursor's shared root policy locally. Fresh Claude Code, Gemini and Cursor sessions remain pending separate authorisation. |
| Skips | No live provider, partner, physical, product engine or remote GitHub Actions run. No changed heavy tests. No external CLI session or publication. |

## Task review

The fresh Codex task reviewer examined the uncommitted diff and new files against the baseline
above. The exact inherited reviewer model was not reported. The reviewer ran
`make test doctor run lint-doc-links plan-status`, checked all 85 task briefs, simulated the
transition and probed a clean wheel. Time ordering and history growth do not apply to the identity
commands. Initial verdict **fail**. Recheck 1 **pass**.

| ID | Severity | Finding and reproduction | Disposition |
| --- | --- | --- | --- |
| R1 | Major | Strict mypy in a separate consumer reported `import-untyped` and `Any` for `project_info()`. The runtime checks passed despite missing type information. | Reproduced before fixing. Added `test_installed_import_keeps_its_types_for_consumers` and `src/hsn_kit/py.typed`. Both archives include the marker. Strict mypy resolves `hsn_kit.metadata.ProjectInfo`. Removing only the marker in a temporary installation reproduced the failure. |

### Project identity group audits

A separate fresh session using `gpt-6.2-astra` with high reasoning effort reviewed the setup from
`aabf8a4` through the approved spec and working changes. The spec review covered revision 10, the 14
first-release C groups, F1-F5, the ten acceptance rows, exclusions, and both directions of the task
graph. The quality review covered the actual diff, tests, archives and consumer behavior. Both
initially failed for R1. After the gate rerun, the reviewer matched package sources and markers in
both archives, verified strict typing outside the checkout and reproduced the negative control.
Final spec verdict **pass**. Final quality verdict **pass**. No unresolved code finding.

## Handoff

The plan grew from 1 task (0 agent, 1 human) to 85 (74 agent, 11 human) across setup and 19 planned
product groups. No discovered-work tasks were added. Setup is still the sole eligible task. Record
the outstanding steering checks or an explicit owner decision on them and obtain approval of the
reviewed identity, steering, layout and order. Keep the setup task and both references until then.

On acceptance remove `personalize-template-project` and the two setup prerequisites. The simulation
leaves 84 tasks (74 agent, 10 human). The first agent task is `define-draft`. Equivalent JSON and
YAML drafts must give the same typed values and invalid fields must fail before scheduling. The
first human task is `freeze-profiles`. Recheck counts and gates on the actual transition before
starting product work.

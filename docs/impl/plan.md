# HSN Kit Implementation Plan

This file holds only remaining work. Use the [specification](../design/spec.md) for promises,
[current state](current.md) for available behavior and the [research register](future-research.md)
for closed questions. Follow the [planning workflow](../guide/planning-workflow.md) for records,
task fields, group audits and acceptance. Run `make plan-status` and check manual dependencies.

Use the [architecture](../design/spec.md#architecture) and
[release checks](../design/spec.md#first-release-acceptance) with each capability. Register the
service, heavy and adapter tests a task needs in the
[test tiers](../guide/development.md#test-tiers). Before scoring a profile, verify its frozen
inputs, expected results, host limits and permissions. Keep negative evidence. A skipped check
cannot certify a claim.

Follow the [scientific foundation](../design/spec.md#scientific-foundation) sequence. Use frozen
reference and synthetic cases through `audit-sizing`. Use the results to prioritise later
measurements. Keep C16 after the scientific work in registry order. Its pilot uses synthetic cases
and does not gate the first release. Approval, source acquisition, engine and host checks remain
required even when field trials are delayed.

## Agent Implementation Tasks

### Scenario contracts -- `scenario-contracts`

#### spike-ss-common

- Serves: `scenario-contracts` -- [Candidate libraries](../design/spec.md#candidate-libraries)
- Agent status: CLEAR
- Research: yes
- Dependencies: Read-only checkout of the pinned `ss-common` release.
- User-visible outcome: Contributors know whether one contract source can generate Pydantic models,
  JSON Schema and Parquet schemas for HSN Kit.
- Scope boundary: One artifact and one closed list only. No production contract and no AGENTS.md
  change without owner approval.
- Data and artifact paths: Scratch branch, task record and `docs/impl/future-research.md` on a
  negative result.
- Execution path: Generate `observations.parquet` and the C10 cause-code list from one ODCS source
  with the released `ss-common` tooling. Compare the output with hand-written JSON Schema and
  Pydantic for the same fields.
- Acceptance gates: Record a recommendation with evidence. Recommending adoption requires a
  released tag and identical validation of valid and invalid fixtures. A negative result adds a
  closed-research section with its reopening condition.
- Documentation target: Task record and `docs/impl/current/contracts.md`.

#### define-draft

- Serves: `scenario-contracts` -- [Scenario contracts](../design/spec.md#scenario-and-run-contract)
- Agent status: CLEAR
- Requires: `decide-contract-source`
- Dependencies: none.
- User-visible outcome: An analyst can validate a draft and locate an offending field before scheduling.
- Scope boundary: Closed versioned fields, units, defaults and references. Defer persistence.
- Data and artifact paths: `contracts/scenario/`, `src/hsn_kit/contracts/`, `tests/contracts/`.
- Execution path: Pin Pydantic and safe JSON/YAML readers. Use one parser for equivalent site, mask,
  time and F2 workload drafts. Run `make test`.
- Acceptance gates: Require identical typed values. Reject duplicate keys, unsafe constructors,
  extras, non-finite numbers, ambiguous units and reversed intervals with paths and no side effects.
- Documentation target: `docs/impl/current/contracts.md`.

#### freeze-revision

- Serves: `scenario-contracts` -- [Scenario contracts](../design/spec.md#scenario-and-run-contract)
- Agent status: CLEAR
- Requires: `define-draft`
- Dependencies: none.
- User-visible outcome: A planner can tell which changes invalidate cached calculations.
- Scope boundary: Resolve immutable inputs and identities. Defer storage.
- Data and artifact paths: `src/hsn_kit/contracts/`, `tests/fixtures/scenarios/`.
- Execution path: Resolve all scenario bindings against a synthetic digest store. Normalise units
  and defaults before RFC 8785 and SHA-256. Preserve string IDs and decimal nanoseconds.
- Acceptance gates: Reordered keys and equivalent units agree. A policy change preserves geometry,
  changed EOP invalidates it and a missing reference blocks freezing. Check separate geometry,
  policy and workload hashes.
- Documentation target: `docs/impl/current/contracts.md`.

#### version-manifest

- Serves: `scenario-contracts` -- [Scenario contracts](../design/spec.md#evidence-contracts)
- Agent status: CLEAR
- Requires: `freeze-revision`
- Dependencies: none.
- User-visible outcome: A reader can establish which results a run supports.
- Scope boundary: Common manifest and descriptors. Domain owners add table schemas later.
- Data and artifact paths: `contracts/evidence/`, `src/hsn_kit/contracts/`, `tests/contracts/`.
- Execution path: Declare required files per type, producer, version, keys, order, units, nulls,
  counts, digests and references. Exercise minimal geometry and prior-version fixtures.
- Acceptance gates: Reject unknown majors, missing required files and changed units before mutation.
  Allow only compatible optional additions. Convert into a new revision retaining a readable
  original. Geometry alone cannot support delivery.
- Documentation target: `docs/impl/current/contracts.md`.

#### score-claims

- Serves: `scenario-contracts` -- [Scenario contracts](../design/spec.md#evidence-contracts)
- Agent status: CLEAR
- Requires: `version-manifest`
- Dependencies: none.
- User-visible outcome: Reviewers can distinguish a failed hypothesis from incomplete evidence.
- Scope boundary: Own `evidence.json`, comparison and clock rules. Defer programme scoring.
- Data and artifact paths: `contracts/evidence/`, `src/hsn_kit/evidence/`, `tests/evidence/`.
- Execution path: Exercise five verdicts and four evidence classes. Separate replay origin,
  approvals and attestations. Include counts, missing stages, maximum, worst epoch and named
  P50/P95/P99 method.
- Acceptance gates: Only pass satisfies a comparison. Replayed flight data stay replayed.
  Calibration, offset, drift and uncertainty crossing a deadline give indeterminate timing even with
  a measured round trip. Pair a passing simulation with an unperformed physical check. Require
  separate verdicts and keep the latter `not_run` with its missing input named.
- Documentation target: `docs/impl/current/contracts.md`.

#### audit-contracts-spec

- Serves: `scenario-contracts` -- [Scenario contracts](../design/spec.md#scenario-and-run-contract)
- Agent status: CLEAR
- Requires: `score-claims`
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Reviewers can reproduce the positive and negative examples.
- Scope boundary: Spec coverage across both lanes. Defer the code quality verdict.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/contracts.md`.
- Execution path: Trace each requirement to a check and an observed result. Try an unsafe draft, a
  changed default and an incompatible prior schema.
- Acceptance gates: Document a reproduction per claim. Missing or skipped evidence blocks
  acceptance. Recheck fixes.
- Documentation target: `docs/impl/current/contracts.md`.

#### audit-contracts

- Serves: `scenario-contracts` -- [Scenario contracts](../design/spec.md#scenario-and-run-contract)
- Agent status: CLEAR
- Requires: `audit-contracts-spec`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of scenario contracts.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of scenario contracts.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/contracts.md`.
- Execution path: Verify the spec verdict and fixes. Try an unsafe draft, a changed default and an
  incompatible prior schema. Inspect code paths, recovery, shared rules and tests for misleading
  passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/contracts.md`.

### Reference profiles -- `reference-profiles`

#### derive-f6

- Serves: `reference-profiles` -- [F6](../design/spec.md#f6---computed-contacts-drive-the-decision)
- Agent status: CLEAR
- Dependencies: none.
- User-visible outcome: A reviewer can check the F6 windows and service pattern before any engine
  runs.
- Scope boundary: Engine-free closed-form geometry for A6 and B6. Defer engine contacts and queue
  counts to their owners.
- Data and artifact paths: `src/hsn_kit/reference/`, `tests/reference/`, `tests/fixtures/profiles/f6/`.
- Execution path: Compute two-body equatorial windows from the declared mu, Earth radius, rotation
  rate, mask and phases at full precision. Classify each burst as served, unserved or within the
  30 s margin. Emit the draft manifest values for the human freeze.
- Acceptance gates: Reproduce the spec window table to 0.1 s, the 32.1 s closest boundary, the
  served-burst lists and the satellite-0 removal. Reject a geometry whose boundary falls inside the
  margin. Keep assumed windows at three decimals.
- Documentation target: `docs/impl/current/profiles.md`.

#### audit-profiles

- Serves: `reference-profiles` -- [Reference profiles](../design/spec.md#reference-experiments)
- Agent status: CLEAR
- Requires: `freeze-profiles`, `freeze-f6`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of reference profiles.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of reference profiles.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/profiles.md`.
- Execution path: Trace each requirement to a check and an observed result. Independently check
  fixture arithmetic and try a manifest without P3 age limits. Inspect code paths, recovery, shared
  rules and tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/profiles.md`.

### Run lifecycle -- `run-lifecycle`

#### create-run-store

- Serves: `run-lifecycle` -- [Run lifecycle](../design/spec.md#scenario-and-run-contract)
- Agent status: RUN NEEDED
- Requires: `audit-contracts`
- Dependencies: Disposable PostgreSQL through Make.
- User-visible outcome: An operator can upgrade and restore revisions, runs and attempts.
- Scope boundary: PostgreSQL keys, migrations and service harness only.
- Data and artifact paths: `src/hsn_kit/db/`, `migrations/`, `tests/integration/`, `make/`.
- Execution path: Pin PostgreSQL, SQLAlchemy and Alembic. Use disposable databases, caller and
  operation keys, distinct trial and attempt IDs and revision references. Wire connected history and
  transaction checks into task policy.
- Acceptance gates: Run `make test-integration` on empty and prior stores. Race independent
  sessions, reject invalid references and verify restoration twice after interrupted upgrade before
  destructive migration.
- Documentation target: `docs/impl/current/runs.md`.

#### guard-workspace

- Serves: `run-lifecycle` -- [Run lifecycle](../design/spec.md#architecture)
- Agent status: RUN NEEDED
- Requires: `create-run-store`
- Dependencies: Disposable store and synthetic grants.
- User-visible outcome: Team members can perform only currently permitted operations.
- Scope boundary: Local authentication, access and file confinement. No remote deployment.
- Data and artifact paths: `src/hsn_kit/access/`, `tests/access/`, `tests/integration/`.
- Execution path: Separate read, submit, acquisition, promotion and export rights per source.
  Constrain files to workspace, bound expansion and rows, pseudonymise trials and redact
  credentials.
- Acceptance gates: Deny unknown and revoked rights, path escapes and oversized archives before
  writes. Check independent sessions via `make test-integration`. Offline mode suppresses scheduled
  and implicit downloads.
- Documentation target: `docs/impl/current/runs.md`.

#### submit-run

- Serves: `run-lifecycle` -- [Run lifecycle](../design/spec.md#scenario-and-run-contract)
- Agent status: RUN NEEDED
- Requires: `guard-workspace`
- Dependencies: Local API and disposable database.
- User-visible outcome: CLI and API submit a frozen revision and return one run ID.
- Scope boundary: Submit and status through one service. Defer execution.
- Data and artifact paths: `src/hsn_kit/cli.py`, `src/hsn_kit/api/`, `src/hsn_kit/runs/`, `tests/integration/`.
- Execution path: Pin FastAPI. Exercise CLI, `POST /v1/runs` and `GET /v1/runs/{id}`. Race identical
  submissions and reuse a key across callers. Generate OpenAPI.
- Acceptance gates: Require 202, one row and the same ID for the run lifetime. Changed payload
  returns 409. Bad input returns 422 or nonzero CLI status with matching field errors. Run
  `make test-integration`.
- Documentation target: `docs/impl/current/runs.md`.

#### publish-attempt

- Serves: `run-lifecycle` -- [Run lifecycle](../design/spec.md#scenario-and-run-contract)
- Agent status: RUN NEEDED
- Requires: `submit-run`
- Dependencies: Disposable store and deterministic faults.
- User-visible outcome: Interruption or cancellation cannot overwrite valid results.
- Scope boundary: One worker, isolated processes and publication. Fixture runner only.
- Data and artifact paths: `src/hsn_kit/runs/`, `tests/integration/`, `$DATA_DIR/<method>/<run-id>/`.
- Execution path: Pass read-only inputs, private attempt outputs and bounded progress. Validate
  hashes, counts and references. Race cancellation against one conditional manifest and status
  transaction. Crash before and after commit.
- Acceptance gates: Run `make test-integration`. Cancel queued and running jobs. Retry lost leases
  within budget with identical inputs and new attempts. First terminal commit wins. Late writers
  lose. Missing output retains diagnostics. A successful run can report a failed claim.
- Documentation target: `docs/impl/current/runs.md`.

#### recover-results

- Serves: `run-lifecycle` -- [Run lifecycle](../design/spec.md#compatibility-and-recovery)
- Agent status: RUN NEEDED
- Requires: `publish-attempt`
- Dependencies: Isolated service, storage and clock.
- User-visible outcome: A user can inspect slices, replay offline and see why inputs are unavailable.
- Scope boundary: Read paths, retention and cleanup. No substitution.
- Data and artifact paths: `src/hsn_kit/results/`, `tests/integration/`, `$DATA_DIR/<method>/<run-id>/`.
- Execution path: Pin PyArrow and DuckDB. Serve manifest and bounded slices through CLI and HTTP.
  Exercise cached access, cleanup, expiry and backup restore.
- Acceptance gates: Run `make test-integration` twice over one connected history. Keep referenced
  files. Mandatory expiry removes protected material and retains only permitted provenance. Deny
  revoked reads. Corrupt or absent inputs block replay until verified restore. Expiry retains only
  permitted provenance.
- Documentation target: `docs/impl/current/runs.md`.

#### audit-runs-spec

- Serves: `run-lifecycle` -- [Run lifecycle](../design/spec.md#scenario-and-run-contract)
- Agent status: CLEAR
- Requires: `recover-results`
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Reviewers can reproduce the positive and negative examples.
- Scope boundary: Spec coverage across both lanes. Defer the code quality verdict.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/runs.md`.
- Execution path: Trace each requirement to a check and an observed result. Race a stale publisher
  against a retry and revoke a cached grant.
- Acceptance gates: Document a reproduction per claim. Missing or skipped evidence blocks
  acceptance. Recheck fixes.
- Documentation target: `docs/impl/current/runs.md`.

#### audit-runs

- Serves: `run-lifecycle` -- [Run lifecycle](../design/spec.md#scenario-and-run-contract)
- Agent status: CLEAR
- Requires: `audit-runs-spec`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of run lifecycle.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of run lifecycle.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/runs.md`.
- Execution path: Verify the spec verdict and fixes. Race a stale publisher against a retry and
  revoke a cached grant. Inspect code paths, recovery, shared rules and tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/runs.md`.

### Catalogue and revisions -- `catalogue-revisions`

#### spike-kn-ontology

- Serves: `catalogue-revisions` -- [Candidate libraries](../design/spec.md#candidate-libraries)
- Agent status: CLEAR
- Requires: `audit-contracts`
- Research: yes
- Dependencies: Read-only install of the pinned `kn-ontology` release in a scratch environment.
- User-visible outcome: Contributors know whether kn-ontology can hold catalogue snapshots and
  membership history without a second hashing rule.
- Scope boundary: Mapping and measurement only. No production dependency.
- Data and artifact paths: Scratch branch, task record and `docs/impl/future-research.md` on a
  negative result.
- Execution path: Map one membership assertion and one element record with publication, acquisition
  and validity times to source snapshots and qualified statements. Compare its canonical JSON with
  RFC 8785 for the same record. Measure the install size and import cost of rdflib.
- Acceptance gates: Record adopt or reject with evidence. Adopt requires lossless round trips,
  retained conflicts and a stated hashing rule that keeps HSN revision hashes RFC 8785. A negative
  result adds a closed-research section with its reopening condition.
- Documentation target: Task record and `docs/impl/current/catalogue.md`.

#### identify-objects

- Serves: `catalogue-revisions` -- [Catalogue and revisions](../design/spec.md#c01---catalogue-and-revisions)
- Agent status: CLEAR
- Requires: `spike-kn-ontology`
- Dependencies: none.
- User-visible outcome: Analysts can reconcile objects across systems and shells.
- Scope boundary: Identity, aliases, acquisitions and dated membership. No live data.
- Data and artifact paths: `contracts/catalogue/`, `src/hsn_kit/catalogue/`, `tests/catalogue/`.
- Execution path: Define stable IDs, reversible adapter mappings, distinct epoch, publication,
  acquisition and validity times and legacy-only Alpha-5 decoding. Test known, synthetic and mixed
  fleets.
- Acceptance gates: Round-trip 100001, 100002 and 123456789. Count shared objects once. Flag
  conflicting rows and unknown membership.
- Documentation target: `docs/impl/current/catalogue.md`.

#### resolve-snapshots

- Serves: `catalogue-revisions` -- [Catalogue and revisions](../design/spec.md#c01---catalogue-and-revisions)
- Agent status: RUN NEEDED
- Requires: `identify-objects`, `audit-runs`
- Dependencies: Disposable catalogue.
- User-visible outcome: A planner can search and freeze a fleet known at cutoff.
- Scope boundary: Persist payloads, attempts and revisions. Defer format adapters.
- Data and artifact paths: `src/hsn_kit/catalogue/`, `migrations/`, `tests/integration/`.
- Execution path: Index system, operator, orbit class and group. Require element and membership
  availability by cutoff, using acquisition if publication is unknown. Label retrospective
  substitutions, age, exclusions and ties.
- Acceptance gates: Run `make test-integration`. Import twice for one payload and two attempts.
  Exclude late acquisition despite early epoch. Quarantine conflicts and ties without promotion.
  Reopen a prior run after edits.
- Documentation target: `docs/impl/current/catalogue.md`.

#### audit-catalogue

- Serves: `catalogue-revisions` -- [Catalogue and revisions](../design/spec.md#c01---catalogue-and-revisions)
- Agent status: CLEAR
- Requires: `resolve-snapshots`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of catalogue and revisions.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of catalogue and revisions.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/catalogue.md`.
- Execution path: Trace each requirement to a check and an observed result. Change only membership
  publication time and try an alias conflict after a good import. Inspect code paths, recovery,
  shared rules and tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/catalogue.md`.

### Primary orbital calculations -- `orbital-geometry`

#### orbit-inputs

- Serves: `orbital-geometry` -- [Primary orbital calculations](../design/spec.md#c02---primary-orbital-calculations)
- Agent status: CLEAR
- Requires: `audit-catalogue`
- Dependencies: none.
- User-visible outcome: An engineer can specify GP, planes, Walker shells and geodetic sites without
  losing meaning.
- Scope boundary: Orbit, state and contact contracts and synthetic generation only.
- Data and artifact paths: `contracts/orbits/`, `src/hsn_kit/orbits/`, `tests/orbits/`.
- Execution path: Implement C02 plane and slot formulae. Specify TEME, UTC, elapsed SI, EOP, leap
  seconds, WGS84 height, mask, refraction, event controls, epoch and model labels.
- Acceptance gates: Check angles independently modulo 360. Reject non-divisible counts, phase
  outside [0,P), wrong frames, unsupported theory and ambiguous height. Never force long IDs through
  TLE.
- Documentation target: `docs/impl/current/orbits.md`.

#### pin-orekit

- Serves: `orbital-geometry` -- [Primary orbital calculations](../design/spec.md#c02---primary-orbital-calculations)
- Agent status: RUN NEEDED
- Requires: `orbit-inputs`
- Dependencies: Approved local toolchains and permitted data.
- User-visible outcome: An operator can reproduce the primary runner build offline.
- Scope boundary: Java 21, Maven Wrapper, Orekit 14.0 and JUnit with pinned data contexts.
- Data and artifact paths: `runners/orekit/`, `make/`, `tests/fixtures/orbits/`.
- Execution path: Add a Make target for the isolated runner and JUnit. Record build IDs, data hashes
  and process limits. Exercise the worker file protocol.
- Acceptance gates: Repeat a small job from local pins. Changed data or unsupported models produce a
  precise failure without invented coordinates. Run on a compatible host. Record when the build
  started so stop rule S4 can measure its two-week timebox.
- Documentation target: `docs/impl/current/orbits.md`.

#### propagate-orbits

- Serves: `orbital-geometry` -- [Primary orbital calculations](../design/spec.md#c02---primary-orbital-calculations)
- Agent status: RUN NEEDED
- Requires: `pin-orekit`, `freeze-orbits`
- Dependencies: Named compatible host and pinned references.
- User-visible outcome: An engineer can reproduce states and visibility on frozen revisions.
- Scope boundary: Primary results independent of packet simulation.
- Data and artifact paths: `runners/orekit/`, `src/hsn_kit/orbits/`, `tests/integration/`.
- Execution path: Run the Orekit target for both GP branches and synthetic models. Persist native
  TEME, named Earth-fixed SI states and clipped contacts. Separate two-body and perturbed models.
  Refine event search.
- Acceptance gates: Require at most 10 m and 0.01 m/s at valid epochs and all three altitude
  classes. Midnight stays one pass and short contacts survive refinement. Missing EOP blocks
  Earth-fixed claims while retaining valid native results.
- Documentation target: `docs/impl/current/orbits.md`.

#### audit-geometry-spec

- Serves: `orbital-geometry` -- [Primary orbital calculations](../design/spec.md#c02---primary-orbital-calculations)
- Agent status: CLEAR
- Requires: `propagate-orbits`
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Reviewers can reproduce the positive and negative examples.
- Scope boundary: Spec coverage across both lanes. Defer the code quality verdict.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/orbits.md`.
- Execution path: Trace each requirement to a check and an observed result. Replay a deep-space
  vector and clip a contact at both boundaries.
- Acceptance gates: Document a reproduction per claim. Missing or skipped evidence blocks
  acceptance. Recheck fixes.
- Documentation target: `docs/impl/current/orbits.md`.

#### audit-geometry

- Serves: `orbital-geometry` -- [Primary orbital calculations](../design/spec.md#c02---primary-orbital-calculations)
- Agent status: CLEAR
- Requires: `audit-geometry-spec`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of primary orbital
  calculations.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of primary orbital calculations.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/orbits.md`.
- Execution path: Verify the spec verdict and fixes. Replay a deep-space vector and clip a contact
  at both boundaries. Inspect code paths, recovery, shared rules and tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/orbits.md`.

### Independent orbit comparison -- `orbit-comparison`

#### run-brahe

- Serves: `orbit-comparison` -- [Independent orbit comparison](../design/spec.md#c08---independent-orbit-comparison)
- Agent status: RUN NEEDED
- Requires: `audit-geometry`
- Dependencies: Frozen C08 cases and compatible host.
- User-visible outcome: A science reviewer obtains a second trajectory from original elements.
- Scope boundary: Isolated Brahe bindings and Rust build. No primary results as inputs.
- Data and artifact paths: `runners/brahe/`, `make/`, `tests/fixtures/orbits/`.
- Execution path: Pin a reproducible Make run with the same constants, data, frames, sites and
  masks. Compute states, transforms and access independently on both search grids. Record provenance
  and shared assumptions.
- Acceptance gates: Exercise the actual build offline. Require non-empty results, a complete pair
  and stable counts on refinement. Unavailable models are unsupported.
- Documentation target: `docs/impl/current/orbit-comparison.md`.

#### match-orbits

- Serves: `orbit-comparison` -- [Independent orbit comparison](../design/spec.md#c08---independent-orbit-comparison)
- Agent status: RUN NEEDED
- Requires: `run-brahe`
- Dependencies: Pinned builds and frozen cases.
- User-visible outcome: Users can find unmatched passes and worst residuals by epoch.
- Scope boundary: Supported profiles only. Keep Earth-fixed and range errors separate.
- Data and artifact paths: `src/hsn_kit/orbits/`, `contracts/orbits/`, `tests/orbits/`.
- Execution path: Define `orbit_residuals.parquet`. Match by object, site and overlap one-to-one.
  Compare native Euclidean residuals before transformed states, circular azimuth, elevation, range
  and boundaries.
- Acceptance gates: Run both engines. Require zero unmatched, ambiguous, split or merged events and
  maxima of 10 m, 0.01 m/s, 0.01 deg and 0.5 s including refinement. Reject empty pairs and one 2 s
  shift. Mark zenith azimuth undefined.
- Documentation target: `docs/impl/current/orbit-comparison.md`.

#### audit-orbits

- Serves: `orbit-comparison` -- [Independent orbit comparison](../design/spec.md#c08---independent-orbit-comparison)
- Agent status: CLEAR
- Requires: `match-orbits`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of independent orbit
  comparison.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of independent orbit comparison.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/orbit-comparison.md`.
- Execution path: Trace each requirement to a check and an observed result. Perturb a single event
  in an otherwise accurate series. Inspect code paths, recovery, shared rules and tests for
  misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/orbit-comparison.md`.

### Point comparisons -- `point-coverage`

#### merge-contacts

- Serves: `point-coverage` -- [Point comparisons](../design/spec.md#c03---point-comparisons)
- Agent status: CLEAR
- Requires: `audit-geometry`, `audit-profiles`
- Dependencies: none.
- User-visible outcome: An analyst can compare systems over the same sites, mask and time denominator.
- Scope boundary: Geometry and unknown bounds only.
- Data and artifact paths: `src/hsn_kit/coverage/`, `tests/coverage/`, `tests/fixtures/f1/`.
- Execution path: Merge touching and overlapping half-open windows per system. Count simultaneous
  distinct spacecraft, common gaps and incremental opportunity relative to a baseline. Compare a
  small sweep to brute force.
- Acceptance gates: Require A 45, B 35, only A 25, both 20, only B 15, neither 0 and union 60
  minutes. Reject 80. Mask B at 15-20 for five unknown minutes and 55-60 bounds over 60.
- Documentation target: `docs/impl/current/coverage.md`.

#### qualify-service

- Serves: `point-coverage` -- [Point comparisons](../design/spec.md#c03---point-comparisons)
- Agent status: CLEAR
- Requires: `merge-contacts`
- Dependencies: none.
- User-visible outcome: A user can see why visibility may provide no service.
- Scope boundary: Separate transparent, routed and assumed profiles from geometry.
- Data and artifact paths: `contracts/links/`, `src/hsn_kit/coverage/`, `tests/coverage/`.
- Execution path: Declare directional links. Check simultaneous terminal and gateway access to one
  spacecraft or a declared route valid at traversal. Track eligibility, beam, RF and rate inputs.
- Acceptance gates: Disconnected spacecraft cannot qualify. Reject routes expiring before traversal.
  Missing facts give unknown. Label assumptions explicitly.
- Documentation target: `docs/impl/current/coverage.md`.

#### audit-points

- Serves: `point-coverage` -- [Point comparisons](../design/spec.md#c03---point-comparisons)
- Agent status: CLEAR
- Requires: `qualify-service`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of point comparisons.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of point comparisons.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/coverage.md`.
- Execution path: Trace each requirement to a check and an observed result. Try a duplicate object,
  uncertain boundary and route expiring mid-hop. Inspect code paths, recovery, shared rules and
  tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/coverage.md`.

### Terminal switching -- `terminal-switching`

#### apply-radio-policy

- Serves: `terminal-switching` -- [Terminal switching](../design/spec.md#c04---terminal-switching)
- Agent status: CLEAR
- Requires: `audit-points`
- Dependencies: none.
- User-visible outcome: An engineer can change acquisition policy on the same contacts.
- Scope boundary: Single and dual readiness without capacity bonding.
- Data and artifact paths: `contracts/terminal/`, `src/hsn_kit/switching/`, `tests/switching/`.
- Execution path: Define hardware, eligibility, preference, ties, failed acquisition and return
  rules. Trace request, ready, first use, overlap and outage causes. Distinguish provider switches
  from satellite handovers.
- Acceptance gates: F1 starts on A, switches at 15, 30, 45 and 55 minutes and gives 3580 s at 5 s or
  3600 s at zero with unchanged geometry. Abort a disappearing 3 s alternative, re-evaluate and
  require independent second-radio readiness.
- Documentation target: `docs/impl/current/switching.md`.

#### audit-switches

- Serves: `terminal-switching` -- [Terminal switching](../design/spec.md#c04---terminal-switching)
- Agent status: CLEAR
- Requires: `apply-radio-policy`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of terminal switching.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of terminal switching.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/switching.md`.
- Execution path: Trace each requirement to a check and an observed result. Remove eligibility at
  acquisition completion and trace both radios. Inspect code paths, recovery, shared rules and tests
  for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/switching.md`.

### Workload and queue contracts -- `workload-ledger`

#### generate-demand

- Serves: `workload-ledger` -- [Workload and queue contracts](../design/spec.md#f2---workload-and-capacity)
- Agent status: CLEAR
- Requires: `audit-contracts`, `audit-profiles`
- Dependencies: none.
- User-visible outcome: A planner can reuse identical expected observations across policies.
- Scope boundary: Shared F2 input and ledger. Defer scoring.
- Data and artifact paths: `contracts/workload/`, `src/hsn_kit/workloads/`, `tests/fixtures/f2/`.
- Execution path: Version `observations.parquet` with eligibility, product rule, site, generation
  and deadline. Generate by workload, device and sample before transmission. Use seed and numeric
  device order.
- Acceptance gates: Require 12 aligned 6400-byte bursts at 0 through 3300 s, 1200 unique keys, 76800
  bytes and 170.67 payload bit/s. Preserve common IDs across populations and include unsent items.
- Documentation target: `docs/impl/current/workloads.md`.

#### predict-fifo

- Serves: `workload-ledger` -- [Workload and queue contracts](../design/spec.md#f2---workload-and-capacity)
- Agent status: CLEAR
- Requires: `generate-demand`
- Dependencies: none.
- User-visible outcome: The sizing model can predict waits before inspecting a packet trace.
- Scope boundary: C10 FIFO kernel for F2, F4 and F5 only.
- Data and artifact paths: `src/hsn_kit/workloads/`, `tests/workloads/`.
- Execution path: Process completions and receipts, expiries, readiness and arrivals in F2 order
  before dispatch. Require full transmission fit. Predict two simultaneous packets from bits B, rate
  R and tick.
- Acceptance gates: Allow exact closure. At 640 bit/s serve 60 packets of 640 bits in 60 s. For B/R
  above two ticks predict order 1 then 2, waits 0 and B/R and separation B/R. Reject invalid units
  or missing rate.
- Documentation target: `docs/impl/current/workloads.md`.

#### audit-workload

- Serves: `workload-ledger` -- [Workload and queue contracts](../design/spec.md#f2---workload-and-capacity)
- Agent status: CLEAR
- Requires: `predict-fifo`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of workload and queue
  contracts.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of workload and queue contracts.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/workloads.md`.
- Execution path: Trace each requirement to a check and an observed result. Permute input order and
  check exact contact closure. Inspect code paths, recovery, shared rules and tests for misleading
  passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/workloads.md`.

### Monitoring over HSN -- `monitoring-delivery`

#### link-products

- Serves: `monitoring-delivery` -- [Monitoring over HSN](../design/spec.md#c14---monitoring-over-hsn)
- Agent status: RUN NEEDED
- Requires: `audit-workload`, `audit-runs`
- Dependencies: Disposable API store and F3 log.
- User-visible outcome: A user can trace a versioned environmental product to its observations and receipts.
- Scope boundary: P4 environmental profile and shared message and product contracts. Defer other profiles.
- Data and artifact paths: `contracts/products/`, `src/hsn_kit/monitoring/`, `tests/integration/`.
- Execution path: Define message, attempt, packet, trace, trial, event and product keys. Trace
  storage, transport, processing, validation and publication. Add versioned API lookup and
  idempotent receipt registration.
- Acceptance gates: Run `make test-integration`. Repeat one event for no change, retain distinct
  duplicates, reject conflicts and missing references. Keep aggregate lineage and completeness.
  Older readings cannot replace the current observation.
- Documentation target: `docs/impl/current/monitoring.md`.

#### score-receipts

- Serves: `monitoring-delivery` -- [Monitoring over HSN](../design/spec.md#c14---monitoring-over-hsn)
- Agent status: CLEAR
- Requires: `link-products`
- Dependencies: none.
- User-visible outcome: P4 and sizing share an inclusive deadline and uncertainty rule.
- Scope boundary: Frozen expected ledger including unsent readings. No field claims.
- Data and artifact paths: `src/hsn_kit/monitoring/`, `tests/monitoring/`.
- Execution path: Use earliest valid consumer evidence, clock intervals, gaps and frozen cutoff.
  Score unrounded T/N and (T+U)/N for any cohort. Track age and aggregate completeness separately.
- Acceptance gates: A straddling interval, absent prior log or empty cohort cannot prove success.
  Distinguish expiry, late and censored. New evidence needs re-evaluation. Invalid products,
  incomplete aggregates and publication alone cannot count.
- Documentation target: `docs/impl/current/monitoring.md`.

#### report-p4

- Serves: `monitoring-delivery` -- [Monitoring over HSN](../design/spec.md#c14---monitoring-over-hsn)
- Agent status: RUN NEEDED
- Requires: `score-receipts`
- Dependencies: Disposable API and frozen fixture.
- User-visible outcome: A reviewer can replay and inspect the P4 claim.
- Scope boundary: Versioned software report and negative control. Name missing physical sensor, path
  and user evidence.
- Data and artifact paths: `tests/fixtures/f3/`, `src/hsn_kit/monitoring/`, `$DATA_DIR/p4/<run-id>/`.
- Execution path: Replay F3 twice through lookup and registration. Save expected and observed
  results, class, trace links and missing stages. Replace an unduplicated timely receipt with a hub
  ACK.
- Acceptance gates: Require 1140 timely, 30 late, 30 missing, 1170 unique and 12 duplicates.
  Substitution gives 1139 timely and 31 missing. At 3360 s inclusive require 60 censored, 95-100%
  bounds and indeterminate at 99%.
- Documentation target: `docs/impl/current/monitoring.md`.

#### audit-monitoring

- Serves: `monitoring-delivery` -- [Monitoring over HSN](../design/spec.md#c14---monitoring-over-hsn)
- Agent status: CLEAR
- Requires: `report-p4`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of monitoring over hsn.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of monitoring over hsn.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/monitoring.md`.
- Execution path: Trace each requirement to a check and an observed result. Reorder receipts,
  truncate logging and check an unsent reading in the denominator. Inspect code paths, recovery,
  shared rules and tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/monitoring.md`.

### Packet simulation -- `packet-simulation`

#### packet-contract

- Serves: `packet-simulation` -- [Packet simulation](../design/spec.md#c09---packet-simulation)
- Agent status: CLEAR
- Requires: `audit-orbits`, `audit-monitoring`, `audit-points`
- Dependencies: none.
- User-visible outcome: An engineer can prepare a bounded F4 case with traceable node identities.
- Scope boundary: Contracts and satgenpy inputs for compatible LEO only.
- Data and artifact paths: `contracts/network/`, `runners/hypatia/`, `tests/fixtures/f4/`.
- Execution path: Map TLE file order reversibly to sites, G, R1, R2 and sink. Declare interfaces,
  links, rates, forwarding, origin, tick, seed and consumed state, route, packet, hop, queue, drop
  and sink events. Tie F2 payloads to trials.
- Acceptance gates: Reject altered or incompatible orbits, inconsistent mappings, shortcuts and
  missing provenance. Verify separate intact and cut topologies with regenerated forwarding.
- Documentation target: `docs/impl/current/packets.md`.

#### pin-hypatia

- Serves: `packet-simulation` -- [Packet simulation](../design/spec.md#c09---packet-simulation)
- Agent status: RUN NEEDED
- Requires: `packet-contract`
- Dependencies: Compatible isolated native build and frozen reference.
- User-visible outcome: A reviewer can distinguish simulator observations from configured inputs.
- Scope boundary: Pin Hypatia commit, satgenpy and ns-3 build with instrumentation. No graph substitute.
- Data and artifact paths: `runners/hypatia/`, `make/`, `tests/integration/`.
- Execution path: Add a Make target for pinned ns3-sat-sim. Capture actual inputs, rates, wire
  sizes, route versions, tick and simulator-side `mobility_events.parquet`. Exercise an empty fixed
  link.
- Acceptance gates: Require 3 ms within one tick for 1000 bits at 1000000 bit/s plus 2 ms
  propagation. Missing or fabricated traces fail. Retain build and induced failure logs. Record when
  the build started so stop rule S4 can measure its two-week timebox.
- Documentation target: `docs/impl/current/packets.md`.

#### native-f4

- Serves: `packet-simulation` -- [Packet simulation](../design/spec.md#c09---packet-simulation)
- Agent status: RUN NEEDED
- Requires: `pin-hypatia`, `freeze-f4`
- Dependencies: Actual pinned engines and approved F4 host.
- User-visible outcome: A planner can follow one message over two ISLs to a receipt or traced failure.
- Scope boundary: Integrated `native_geometry` example. No mobility substitution.
- Data and artifact paths: `runners/hypatia/`, `tests/integration/`, `$DATA_DIR/f4/<run-id>/`.
- Execution path: Run all three engines on common elements. Compare native positions, ranges and
  validity to Orekit, C08 events and unloaded timing to per-hop wire, propagation and processing
  sums. Join tagged payload to sink validation.
- Acceptance gates: Require G to R1 to R2 and one timely receipt. Repeat without R1 to R2 from
  setup, same injection, no retry or alternate. Require injection, traced drop or no route and no
  receipt through deadline. Generator abort or geometry mismatch changing feasibility fails.
- Documentation target: `docs/impl/current/packets.md`.

#### loaded-f4

- Serves: `packet-simulation` -- [Packet simulation](../design/spec.md#f4---integrated-orbital-path)
- Agent status: RUN NEEDED
- Requires: `native-f4`
- Dependencies: Native host and sealed predictions.
- User-visible outcome: A reviewer can compare a sizing prediction to actual packet starts.
- Scope boundary: Native first-link FIFO only. No validation of the sweep or switch model.
- Data and artifact paths: `src/hsn_kit/workloads/`, `runners/hypatia/`, `$DATA_DIR/f4/<run-id>/`.
- Execution path: Save C10 predictions before trace inspection. Inject devices 1 and 2
  simultaneously in order on idle intact path with space for both, no gap, retries or competition.
  Verify wire bits, rate and tick against consumed inputs. Join by packet and observation.
- Acceptance gates: Require waits 0 and B/R and separation B/R within one tick, both ISLs each, no
  loss and two distinct timely receipts. Save residuals. Shift only the second start two ticks from
  exact prediction and require failure.
- Documentation target: `docs/impl/current/packets.md`.

#### drive-mobility

- Serves: `packet-simulation` -- [Packet simulation](../design/spec.md#c09---packet-simulation)
- Agent status: RUN NEEDED
- Requires: `native-f4`
- Dependencies: Pinned Hypatia and Orekit.
- User-visible outcome: An engineer can run Hypatia with frozen Orekit states controlling position,
  delay and eligibility.
- Scope boundary: Implement `orekit_replay` without extrapolation or native fallback.
- Data and artifact paths: `runners/hypatia/`, `contracts/network/`, `tests/integration/`.
- Execution path: Bind mode, adapter build, trajectory digest, map, origin, tick, frame, units,
  interval and interpolation to cache and manifest. Instrument consumed samples independently.
- Acceptance gates: Reject duplicate epochs, coverage gaps and mapping errors before execution.
  Invalidate cache on mode or interpolation changes. Verify intermediate states affect simulator
  range, delay and eligibility.
- Documentation target: `docs/impl/current/packets.md`.

#### shift-contact

- Serves: `packet-simulation` -- [Packet simulation](../design/spec.md#c09---packet-simulation)
- Agent status: RUN NEEDED
- Requires: `drive-mobility`
- Dependencies: Pinned engines and second trajectory.
- User-visible outcome: A reviewer can verify that motion changes a simulator link and packet outcome.
- Scope boundary: F4 adapter comparison only. Keep native series separate.
- Data and artifact paths: `tests/integration/`, `$DATA_DIR/f4/<run-id>/`.
- Execution path: Run intact replay for both ISLs and timely receipt. Change only G, regenerate
  dependent links and routes and hold injection, topology, sites, policy, seed and packet fixed.
  Disable buffering, retries and alternatives.
- Acceptance gates: Compare to independent Orekit at input and intermediate times and each
  transition once within all limits. Require changed position at injection, later opening, traced
  denial and no receipt through deadline. Observe through both endpoints. Extra events,
  forwarding-only edits and missing traces fail.
- Documentation target: `docs/impl/current/packets.md`.

#### audit-packets-spec

- Serves: `packet-simulation` -- [Packet simulation](../design/spec.md#c09---packet-simulation)
- Agent status: CLEAR
- Requires: `loaded-f4`, `shift-contact`
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Reviewers can reproduce the positive and negative examples.
- Scope boundary: Spec coverage across both lanes. Defer the code quality verdict.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/packets.md`.
- Execution path: Trace each requirement to a check and an observed result. Reconstruct all five
  runs from simulator evidence. Challenge fallback and the two-tick perturbation.
- Acceptance gates: Document a reproduction per claim. Missing or skipped evidence blocks
  acceptance. Recheck fixes.
- Documentation target: `docs/impl/current/packets.md`.

#### audit-packets

- Serves: `packet-simulation` -- [Packet simulation](../design/spec.md#c09---packet-simulation)
- Agent status: CLEAR
- Requires: `audit-packets-spec`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of packet simulation.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of packet simulation.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/packets.md`.
- Execution path: Verify the spec verdict and fixes. Reconstruct all five runs from simulator
  evidence. Challenge fallback and the two-tick perturbation. Inspect code paths, recovery, shared
  rules and tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/packets.md`.

### Satellite IoT sizing -- `iot-dimensioning`

#### account-queues

- Serves: `iot-dimensioning` -- [Satellite IoT sizing](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `audit-monitoring`
- Dependencies: none.
- User-visible outcome: A planner can find limiting devices, links, storage or gateways.
- Scope boundary: Shared demand and FIFO kernel. No calibrated field capacity.
- Data and artifact paths: `src/hsn_kit/sizing/`, `tests/sizing/`.
- Execution path: Vary C10 device, placement, burst, buffer, sleep, expiry, retry, service and
  gateway profiles. Separate device and network queues and persistent storage. Report all C10
  traffic, age, loss and utilisation measures by direction.
- Acceptance gates: Balance opening plus arrivals with forwarded, dropped, expired and remaining
  units per queue. Retry adds traffic without a new observation. Reject lost items and retain
  traces. Withhold capacity without links and energy or cost without complete profiles and nonzero
  denominators.
- Documentation target: `docs/impl/current/sizing.md`.

#### rank-populations

- Serves: `iot-dimensioning` -- [Satellite IoT sizing](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `account-queues`
- Dependencies: none.
- User-visible outcome: A planner can inspect each population and its aggregate and per-device verdicts.
- Scope boundary: F2 synthetic scoring only.
- Data and artifact paths: `src/hsn_kit/sizing/`, `tests/fixtures/f2/`, `tests/sizing/`.
- Execution path: Apply C14 bounds twice. Require a device target in (0,100]. Report worst fraction,
  failing and indeterminate devices, largest passing point, next higher failure if known and
  bottleneck without assuming monotonicity.
- Acceptance gates: At 99% and 90% require 60 pass, 61 fail at 720/732 with device 61 at zero and
  100 at 720 timely and 480 expired. Doubling gives 1200. Check 11/12 pass, 10/12 fail despite 1198
  overall, ten plus one censored indeterminate, empty cohorts, no pass and no higher failure.
- Documentation target: `docs/impl/current/sizing.md`.

#### compare-policies

- Serves: `iot-dimensioning` -- [Satellite IoT sizing](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `rank-populations`, `audit-switches`
- Dependencies: none.
- User-visible outcome: An analyst can trace switching delay on one workload.
- Scope boundary: F5 assumed service only. Keep model labels.
- Data and artifact paths: `src/hsn_kit/sizing/`, `tests/fixtures/f5/`, `tests/sizing/`.
- Execution path: Run A, B, 5 s and 30 s with identical 1200 F2 keys and one 640 bit/s server. Join
  misses to bursts, deadlines, sites and causes. Report gains without investment advice absent
  costs, period and valuation. Identify the interruption interval, traffic, direction and
  uncertainty to capture later for the C10 boundary comparison.
- Acceptance gates: Require 900, 700, 1200 and 1160 timely and only the 5 s combined pass. Locate
  four ten-item losses. At 20, 21, 23 and 24 s require 1200, 1196, 1188 and 1184. Verify device 100
  at 8/12 for 21 s and devices 98-100 at 8/12 for 23 s. Explain why 20 s passes and 21 s fails
  despite passing the aggregate target. Reject readiness alone as evidence of resumed service.
- Documentation target: `docs/impl/current/sizing.md`.

#### size-computed-contacts

- Serves: `iot-dimensioning` -- [F6](../design/spec.md#f6---computed-contacts-drive-the-decision)
- Agent status: RUN NEEDED
- Requires: `compare-policies`, `audit-orbits`, `audit-profiles`
- Dependencies: Pinned Orekit and Brahe runners and the frozen F6 manifest.
- User-visible outcome: A planner sees delivery verdicts computed from orbit contacts, not assumed
  windows.
- Scope boundary: F6 two-body contacts, C04 policy and C10 scoring. No operator, RF or perturbation
  claim.
- Data and artifact paths: `src/hsn_kit/sizing/`, `tests/sizing/`, `tests/heavy/`,
  `$DATA_DIR/sizing/<run-id>/`.
- Execution path: Run F6 sizing from the frozen closed-form windows in ordinary CI. Run Orekit and
  Brahe contacts in the CIRS frame with zero EOP through `make test-heavy TESTS=tests/heavy/test_f6.py`.
  Score aggregate, device and combined verdicts and report assumed-window verdicts beside them.
- Acceptance gates: Require 900, 900 and 1200 with every device at 9, 9 and 12 of 12, so A6 alone and
  B6 alone fail and the hybrid passes both targets. The removal control gives 1100 with every device
  at 11 of 12 and all 100 misses `no_service`. The assumed hybrid gives 915 with devices 1-15 at 10
  of 12 and devices 16-100 at 9 of 12. Engine windows match
  within 0.5 s and give identical verdicts. An in-tolerance flip at any verdict level is
  `indeterminate` with reason `model_sensitivity`. An unsupported engine leaves acceptance open.
- Documentation target: `docs/impl/current/sizing.md`.

#### audit-sizing

- Serves: `iot-dimensioning` -- [Satellite IoT sizing](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `size-computed-contacts`, `audit-packets`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of satellite iot sizing.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of satellite iot sizing.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/sizing.md`.
- Execution path: Trace each requirement to a check and an observed result. Reconcile F2 and F5 to
  the ledger and verify the prospective C10 prediction against loaded native F4 and its negative
  control. Check the [scientific foundation](../design/spec.md#scientific-foundation) without
  programme measurements. Trace the upstream F1 and F3 controls, independent orbit checks and five
  F4 runs to their audited manifests. Inspect code paths, recovery, shared rules and tests for
  misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes. Block acceptance on missing engine evidence,
  unexplained out-of-tolerance differences or a missed negative control. Confirm that field capacity
  remains unverified.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/sizing.md`.

### Decision evaluations -- `decision-evaluations`

#### evaluation-contracts

- Serves: `decision-evaluations` -- [Decision evaluations](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `audit-sizing`, `audit-runs`
- Dependencies: none.
- User-visible outcome: Every sweep, run difference and cost report has one versioned contract.
- Scope boundary: Schemas and validation only. Defer storage, execution and transports.
- Data and artifact paths: `contracts/evaluations/`, `src/hsn_kit/contracts/`, `tests/contracts/`.
- Execution path: Define the sweep request and record, the derived-evaluation manifest, run-difference
  and cost reports, the cost profile and the closed lists for causes, point statuses, report states
  and withheld reasons once. Derive Python validation from them.
- Acceptance gates: Reject unknown majors, values outside each closed list, a cost profile without
  unit or period and a sweep without range or step. Prior-version fixtures stay readable.
- Documentation target: `docs/impl/current/evaluations.md`.

#### store-evaluations

- Serves: `decision-evaluations` -- [Decision evaluations](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: RUN NEEDED
- Requires: `evaluation-contracts`
- Dependencies: Disposable PostgreSQL through Make.
- User-visible outcome: A derived report keeps one identity, survives crashes and respects every
  input's permissions.
- Scope boundary: Derived-evaluation records, lifecycle and retention. Defer sweep, difference and
  cost logic.
- Data and artifact paths: `src/hsn_kit/db/`, `migrations/`, `src/hsn_kit/evaluations/`,
  `tests/integration/`, `$DATA_DIR/<method>/<id>/`.
- Execution path: Add Alembic revisions for derived evaluations and their source references. Run them
  as jobs under the run lifecycle with digest identity, preflight of replay count and storage, and
  the states awaited, published, failed and deleted.
- Acceptance gates: Run `make test-integration`. The same digest returns the stored result. Revoking
  any input, including a cost profile, makes the report unavailable on reads, cached reads and
  exports. A referenced run keeps its record and non-protected files until every referencing report
  is deleted. Expiring a referenced run's licence removes its protected material and makes each
  dependent report unavailable. Failed and deleted reports are never requeued. An over-budget
  request is rejected before allocation. Register these transaction cases in task policy.
- Documentation target: `docs/impl/current/evaluations.md`.

#### run-sweeps

- Serves: `decision-evaluations` -- [Decision evaluations](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: RUN NEEDED
- Requires: `store-evaluations`
- Dependencies: Disposable store and a deterministic virtual clock.
- User-visible outcome: A sweep reports only after every tested value has finished, even across
  crashes and cancellation.
- Scope boundary: Sweep records, child runs, aggregation and recovery. Defer bracket reporting.
- Data and artifact paths: `src/hsn_kit/evaluations/`, `tests/evaluations/`, `tests/integration/`.
- Execution path: Validate tested values, resolve one child revision per value, preflight the sum and
  enqueue aggregation idempotently on each child commit and by a startup scan. Build a small
  reference model of sweep state and drive virtual-time interleavings against it.
- Acceptance gates: Reject an empty list, duplicates and wrong types before scheduling and order
  numeric values. Reject an over-budget sweep before any child is allocated. Cover lease loss with a
  late writer, cancel racing a child retry, a crash after the last child commit and an all-cancelled
  sweep. Each yields at most one report whose digest covers child revisions, outcomes and
  cancellation. A failed child is `not_run`, cancelling cancels queued children and a cancelled
  sweep's report records the cancellation. A repeated key returns the same sweep and a changed
  request returns 409. Register these transaction cases in task policy.
- Documentation target: `docs/impl/current/evaluations.md`.

#### search-tipping

- Serves: `decision-evaluations` -- [Decision evaluations](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `run-sweeps`
- Dependencies: none.
- User-visible outcome: A planner sees every value where an aggregate, combined or device verdict
  changes.
- Scope boundary: Bracket reports over sweep results. No interpolation and no monotonic assumption.
- Data and artifact paths: `src/hsn_kit/evaluations/`, `tests/evaluations/`, `tests/fixtures/f5/`.
- Execution path: Compare adjacent tested values at every verdict level. Report first failing
  devices and the binding resource. Mark failed values `not_run` and clean ranges `no_transition`.
- Acceptance gates: F5 from 0 to 30 s gives combined 20|21, aggregate 23|24 and device changes at each
  step to 30 s for devices 100 down to 91, with link time after switch readiness as the binding
  resource. F2 gives 60|61 with device 61 and the 60-message contact capacity as the binding
  resource. A stub pass, fail, pass, fail sequence gives three changes, and a failed third value
  gives `not_run` that splits the brackets. An indeterminate point splits a bracket. A clean range
  reports `no_transition` with its range and step. Reject 20.5 s or any interpolated value and a
  single reported boundary.
- Documentation target: `docs/impl/current/evaluations.md`.

#### diff-runs

- Serves: `decision-evaluations` -- [Decision evaluations](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `store-evaluations`
- Dependencies: none.
- User-visible outcome: An analyst can read why each observation changed between two runs.
- Scope boundary: Run difference and ordered cause rules. Refuse runs with different keys.
- Data and artifact paths: `src/hsn_kit/evaluations/`, `tests/evaluations/`, `tests/fixtures/f5/`.
- Execution path: Join ledgers on observation keys in DuckDB. Apply the cause rules in order with one
  counterfactual replay per switch event reused for every overlapping miss.
- Acceptance gates: F5 5 s against 30 s lists one changed policy hash, changed counts per stage and
  40 `switch_delay` misses for devices 91-100 with contributing `queued_behind`. A alone against 5 s
  lists 300 `no_service` misses. In the 121-device control devices 91-120 keep `switch_delay` and
  device 121 gets `queued_behind` with contributing `switch_delay`. A 0.5 s partial contact gives
  `no_service`. Every miss has exactly one primary cause from the closed list. One replay per switch
  event serves every overlapping miss. Different keys are refused.
- Documentation target: `docs/impl/current/evaluations.md`.

#### compare-costs

- Serves: `decision-evaluations` -- [Decision evaluations](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `store-evaluations`
- Dependencies: none.
- User-visible outcome: A planner sees the cost per additional timely observation only when it is
  meaningful.
- Scope boundary: Figures and gain bounds. No recommendation.
- Data and artifact paths: `src/hsn_kit/evaluations/`, `tests/evaluations/`, `tests/fixtures/f5/`.
- Execution path: Check ledger equality, then compute gain bounds from definite and possible timely
  counts and apply the withheld reasons in order.
- Acceptance gates: Require 2.00, 2.31, `no_gain` for B alone and bounds 280 to 300 at 2.14 to 2.00.
  Require `missing_cost`, explicit zero as zero, `ledger_mismatch` for 60 against 100 devices and for
  a changed deadline, and `period_mismatch`.
- Documentation target: `docs/impl/current/evaluations.md`.

#### expose-evaluations

- Serves: `decision-evaluations` -- [Decision evaluations](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: RUN NEEDED
- Requires: `search-tipping`, `diff-runs`, `compare-costs`
- Dependencies: Local API and disposable database.
- User-visible outcome: CLI and API submit, read, cancel and delete sweeps and evaluations with the
  same rules as runs.
- Scope boundary: Routes, CLI subcommands and OpenAPI. No browser work.
- Data and artifact paths: `src/hsn_kit/cli.py`, `src/hsn_kit/api/`, `tests/integration/`.
- Execution path: Add `POST`/`GET /v1/sweeps`, `POST /v1/sweeps/{id}/cancel`, `POST`/`GET
  /v1/evaluations`, `DELETE /v1/evaluations/{id}`, `hsn-kit sweep`, `hsn-kit sweep cancel`,
  `hsn-kit compare` and `hsn-kit compare delete`. Generate OpenAPI.
- Acceptance gates: Run `make test-integration`. CLI and API return the same 202, 409 and 422 results
  and field errors. A repeated idempotency key returns the same sweep or evaluation. Repeated cancel
  and delete are no-ops. A caller without authority is refused. Race cancel against publication.
  Register these transaction cases in task policy.
- Documentation target: `docs/impl/current/evaluations.md`.

#### audit-evaluations-spec

- Serves: `decision-evaluations` -- [Decision evaluations](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `expose-evaluations`
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Reviewers can reproduce the positive and negative examples.
- Scope boundary: Spec coverage across both lanes. Defer the code quality verdict.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/evaluations.md`.
- Execution path: Trace each requirement to a check and an observed result. Crash a worker after the
  last child, revoke a cost profile and delete a report that references a run.
- Acceptance gates: Document a reproduction per claim. Missing or skipped evidence blocks
  acceptance. Recheck fixes.
- Documentation target: `docs/impl/current/evaluations.md`.

#### audit-evaluations

- Serves: `decision-evaluations` -- [Decision evaluations](../design/spec.md#c10---satellite-iot-infrastructure-sizing)
- Agent status: CLEAR
- Requires: `audit-evaluations-spec`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of decision evaluations.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of decision evaluations.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/evaluations.md`.
- Execution path: Verify the spec verdict and fixes. Crash a worker after the last child, revoke a cost
  profile and delete a referencing report. Inspect code paths, recovery, shared rules and tests for
  misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/evaluations.md`.

### Interactive input and refresh -- `scenario-inputs`

#### stage-scenarios

- Serves: `scenario-inputs` -- [Interactive input and refresh](../design/spec.md#c05---interactive-input-and-refresh)
- Agent status: RUN NEEDED
- Requires: `audit-catalogue`
- Dependencies: Disposable catalogue.
- User-visible outcome: Analysts can preview equivalent draft, site and fleet edits.
- Scope boundary: Staging and diff for JSON, YAML, site CSV and GP CSV or JSON. No network.
- Data and artifact paths: `src/hsn_kit/inputs/`, `tests/inputs/`, `tests/integration/`.
- Execution path: Use one service for CLI, HTTP and scheduled callers. Show new, changed, missing,
  stale, rejected and conflicting rows with file, field and restored defaults. Support manual or
  saved clean-only promotion and explicit draft rebase.
- Acceptance gates: Run `make test-integration`. Equivalent edits agree. Reject empty groups,
  invalid units, conflicts and interrupted promotion without changing prior snapshots, drafts or
  replays.
- Documentation target: `docs/impl/current/inputs.md`.

#### stage-elements

- Serves: `scenario-inputs` -- [Interactive input and refresh](../design/spec.md#c05---interactive-input-and-refresh)
- Agent status: CLEAR
- Requires: `stage-scenarios`
- Dependencies: none.
- User-visible outcome: Users can import the other approved encodings with provenance.
- Scope boundary: Supported OMM XML and KVN, legacy TLE and curated catalogue references. No scraping.
- Data and artifact paths: `src/hsn_kit/inputs/`, `tests/fixtures/catalogue/`.
- Execution path: Map fixtures to shared preview. Keep dated facts and URLs, enforce export rights,
  bound parsing and restrict legacy decoding to TLE.
- Acceptance gates: Equivalent IDs and epochs agree. Reject unsupported theory, malformed XML, lossy
  IDs or unauthorised imports with file and field details. Preserve prior state.
- Documentation target: `docs/impl/current/inputs.md`.

#### schedule-gp

- Serves: `scenario-inputs` -- [Interactive input and refresh](../design/spec.md#c05---interactive-input-and-refresh)
- Agent status: RUN NEEDED
- Requires: `stage-scenarios`
- Dependencies: Recorded responses and disposable database.
- User-visible outcome: Operators can schedule controlled GP group refreshes.
- Scope boundary: One due-refresh command, recorded responses and central durable lease. Defer live acquisition.
- Data and artifact paths: `src/hsn_kit/inputs/`, `migrations/`, `tests/integration/`.
- Execution path: Request compressed CSV when available without redirects. Race clients across
  restarts using fake time. Persist request time, suspension and explicit human review. Keep
  credentials in acquisition only.
- Acceptance gates: Run `make test-integration`. Fetch once when needed and at least two hours apart
  even on retry. Suspend on every non-200 including 301 and 403, malformed input or empty group.
  Browser, restart, label or endpoint changes cannot bypass suspension or the stricter source
  cadence. Block unknown rights and policies. Clean refresh preserves offline replay.
- Documentation target: `docs/impl/current/inputs.md`.

#### edit-scenario

- Serves: `scenario-inputs` -- [Interactive input and refresh](../design/spec.md#c05---interactive-input-and-refresh)
- Agent status: RUN NEEDED
- Requires: `stage-elements`, `schedule-gp`, `audit-packets`
- Dependencies: Local browser and disposable service.
- User-visible outcome: A user can preview manual and file edits through one form.
- Scope boundary: Introduce workspace shell after the integrated example. Defer result views.
- Data and artifact paths: `web/`, `make/`, `tests/fixtures/catalogue/`.
- Execution path: Pin TypeScript, React, pnpm, Vite and Playwright. Generate client from OpenAPI.
  Edit site, mask, time, shell, membership, workload and policies. Show search, diff, promotion and
  rebase controls.
- Acceptance gates: Add and run the offline browser Make target. Equivalent form and file edits
  agree. Block unauthorised promotion, stale drafts and suspended refresh. Reopen the prior run.
- Documentation target: `docs/impl/current/inputs.md`.

#### audit-inputs-spec

- Serves: `scenario-inputs` -- [Interactive input and refresh](../design/spec.md#c05---interactive-input-and-refresh)
- Agent status: CLEAR
- Requires: `edit-scenario`
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Reviewers can reproduce the positive and negative examples.
- Scope boundary: Spec coverage across both lanes. Defer the code quality verdict.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/inputs.md`.
- Execution path: Trace each requirement to a check and an observed result. Replay a redirect across
  restart and compare staged form and file previews.
- Acceptance gates: Document a reproduction per claim. Missing or skipped evidence blocks
  acceptance. Recheck fixes.
- Documentation target: `docs/impl/current/inputs.md`.

#### audit-inputs

- Serves: `scenario-inputs` -- [Interactive input and refresh](../design/spec.md#c05---interactive-input-and-refresh)
- Agent status: CLEAR
- Requires: `audit-inputs-spec`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of interactive input and
  refresh.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of interactive input and refresh.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/inputs.md`.
- Execution path: Verify the spec verdict and fixes. Replay a redirect across restart and compare
  staged form and file previews. Inspect code paths, recovery, shared rules and tests for misleading
  passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/inputs.md`.

### Visualisation and export -- `comparison-workspace`

#### inspect-results

- Serves: `comparison-workspace` -- [Visualisation and export](../design/spec.md#c06---visualisation-and-export)
- Agent status: RUN NEEDED
- Requires: `audit-inputs`, `audit-sizing`
- Dependencies: Local browser and frozen results.
- User-visible outcome: An analyst can trace a gap or observation to the limiting stage.
- Scope boundary: Shared selection, timeline, table and evidence. Keep visual sampling outside metrics.
- Data and artifact paths: `web/src/`, `web/tests/`, `src/hsn_kit/results/`.
- Execution path: Pin ECharts. Use one run, clock, object and selection. Distinguish A only, B only,
  both, neither and unknown with labels and colour, larger-set baseline contributions and separate
  geometry, service, packet and receipt layers.
- Acceptance gates: Run offline Playwright. Trace an F5 miss to inputs and stage, open a switch
  event and inspect unknown data. Discard delayed old responses and keep the last identified
  complete view.
- Documentation target: `docs/impl/current/workspace.md`.

#### link-map-globe

- Serves: `comparison-workspace` -- [Visualisation and export](../design/spec.md#c06---visualisation-and-export)
- Agent status: RUN NEEDED
- Requires: `inspect-results`
- Dependencies: Browser with intact F4 results.
- User-visible outcome: Users can inspect F4 while retaining selection in both views.
- Scope boundary: Interactive 2D map and CesiumJS globe with local assets. Exclude regional modelling.
- Data and artifact paths: `web/src/`, `web/tests/`, `tests/fixtures/f4/`.
- Execution path: Pin CesiumJS. Start fresh browser with external traffic blocked. Select R1 on the
  map at epoch one, switch to globe, rotate, zoom, scrub to epoch two, select R2 and return to the
  map.
- Acceptance gates: Run offline browser checks. Compare run, object, instant and source state with
  timeline, table and evidence at each step. Fail on missing views, remote requests, stale selection
  or derived display metrics.
- Documentation target: `docs/impl/current/workspace.md`.

#### export-results

- Serves: `comparison-workspace` -- [Visualisation and export](../design/spec.md#c06---visualisation-and-export)
- Agent status: RUN NEEDED
- Requires: `inspect-results`
- Dependencies: Synthetic rights and browser service.
- User-visible outcome: A recipient can see what is included and replayable.
- Scope boundary: Authorised manifest, summary JSON, CSV and scientific Parquet. Defer partner exchange.
- Data and artifact paths: `src/hsn_kit/results/`, `web/tests/`, `tests/integration/`.
- Execution path: Stream server results with source, model, digest and withheld categories. Exercise
  CLI and browser exports after playback and a grant change. Reopen a permitted bundle offline.
- Acceptance gates: Run browser and service checks. F1 gives 3580 s at both speeds and zoom levels.
  Restricted summaries identify omissions and replay limits. Revocation blocks cached exports
  without leakage.
- Documentation target: `docs/impl/current/workspace.md`.

#### show-evaluations

- Serves: `comparison-workspace` -- [Visualisation and export](../design/spec.md#c06---visualisation-and-export)
- Agent status: RUN NEEDED
- Requires: `inspect-results`, `audit-evaluations`
- Dependencies: Local browser and stored evaluation fixtures.
- User-visible outcome: An analyst can read run differences and sweep brackets beside the evidence.
- Scope boundary: Run-difference and sweep panels in the evidence view. No cost panel.
- Data and artifact paths: `web/src/`, `web/tests/`.
- Execution path: Read stored reports through the generated client under the shared selection. Show
  changed hashes, counts, causes, brackets, `not_run` points and `no_transition` results.
- Acceptance gates: Run offline Playwright. Discard stale responses on a run change, show an
  unavailable report after revocation and never derive a verdict, count or cause in the browser.
- Documentation target: `docs/impl/current/workspace.md`.

#### audit-workspace

- Serves: `comparison-workspace` -- [Visualisation and export](../design/spec.md#c06---visualisation-and-export)
- Agent status: CLEAR
- Requires: `link-map-globe`, `export-results`, `show-evaluations`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of visualisation and export.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of visualisation and export.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/workspace.md`.
- Execution path: Trace each requirement to a check and an observed result. Block remote assets,
  race two runs and reconcile exported totals with source rows. Inspect code paths, recovery, shared
  rules and tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/workspace.md`.

### Hybrid LEO network -- `orbital-relay-evidence`

#### trace-relays

- Serves: `orbital-relay-evidence` -- [Hybrid LEO network](../design/spec.md#c11---hybrid-leo-network)
- Agent status: CLEAR
- Requires: `audit-packets`
- Dependencies: none.
- User-visible outcome: P1 engineers can reconstruct a simulated flow.
- Scope boundary: Version P1 trial, fault and route inputs. No flight trial.
- Data and artifact paths: `contracts/p1/`, `src/hsn_kit/relay/`, `tests/relay/`.
- Execution path: Join source, gateway, relays, exit, hub and consumer by trial, direction, flow and
  interval. Separate controller intent, actual hops and disruption origin. Measure clock-bounded
  latency, propagation, RTT, goodput, losses, switches and outages.
- Acceptance gates: Require consecutive distinct ISLs on one simulated F4 flow. Two sessions,
  intervening ground, RTT or endpoint logs alone leave flight indeterminate with `route_unverified`.
- Documentation target: `docs/impl/current/relay.md`.

#### report-p1

- Serves: `orbital-relay-evidence` -- [Hybrid LEO network](../design/spec.md#c11---hybrid-leo-network)
- Agent status: CLEAR
- Requires: `trace-relays`
- Dependencies: none.
- User-visible outcome: P1 reviewers can score route and disruption separately.
- Scope boundary: Simulated F4 and independent 1 Hz replay.
- Data and artifact paths: `tests/fixtures/p1/`, `$DATA_DIR/p1/<run-id>/`.
- Execution path: Freeze fault and three-receipt stability policy. Run versioned inputs and report
  offered load, expectations, actuals, classes, traces and missing session telemetry and physical
  performance evidence.
- Acceptance gates: Fault at 10, losses through 12 and receipts at 13, 14, 15 yield 3 s. Truncate at
  14 for censored recovery. Keep route simulated and disruption replayed.
- Documentation target: `docs/impl/current/relay.md`.

#### audit-relays

- Serves: `orbital-relay-evidence` -- [Hybrid LEO network](../design/spec.md#c11---hybrid-leo-network)
- Agent status: CLEAR
- Requires: `report-p1`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of hybrid leo network.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of hybrid leo network.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/relay.md`.
- Execution path: Trace each requirement to a check and an observed result. Join unrelated one-hop
  sessions and try censored recovery. Inspect code paths, recovery, shared rules and tests for
  misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/relay.md`.

### Multi-constellation access -- `provider-interoperability`

#### profile-equipment

- Serves: `provider-interoperability` -- [Multi-constellation access](../design/spec.md#c12---multi-constellation-access)
- Agent status: CLEAR
- Requires: `audit-switches`
- Dependencies: none.
- User-visible outcome: P2 engineers can check whether results apply to equipment and operator scope.
- Scope boundary: Version terminal, hub, chains, modem, antenna, bands, region, service, adapter and
  firmware profiles. No hardware access.
- Data and artifact paths: `contracts/p2/`, `src/hsn_kit/interoperability/`, `tests/interoperability/`.
- Execution path: Separate approval records from test evidence. Match the entire applicability scope
  before any interoperability decision.
- Acceptance gates: Changed firmware, hardware or missing authority cannot inherit a pass. Preserve
  prior results. Simulation cannot establish operator approval.
- Documentation target: `docs/impl/current/interoperability.md`.

#### report-p2

- Serves: `provider-interoperability` -- [Multi-constellation access](../design/spec.md#c12---multi-constellation-access)
- Agent status: CLEAR
- Requires: `profile-equipment`, `audit-workload`
- Dependencies: none.
- User-visible outcome: A reviewer can compare both providers and switch directions on one workload.
- Scope boundary: Executable replay with physical approvals and bench evidence outstanding.
- Data and artifact paths: `tests/fixtures/p2/`, `$DATA_DIR/p2/<run-id>/`.
- Execution path: Run A, B, A to B and B to A. Report request, acquisition, ready, confirmed
  payload, continuity, rate, loss, duplicates and tail delay with expected and observed values,
  replay labels and traces.
- Acceptance gates: At 10, 12 and 13 s require 2 s readiness and 3 s to payload under a 4 s limit. A
  5 s reverse transition fails independently.
- Documentation target: `docs/impl/current/interoperability.md`.

#### audit-providers

- Serves: `provider-interoperability` -- [Multi-constellation access](../design/spec.md#c12---multi-constellation-access)
- Agent status: CLEAR
- Requires: `report-p2`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of multi-constellation access.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of multi-constellation access.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/interoperability.md`.
- Execution path: Trace each requirement to a check and an observed result. Change one profile
  version and inspect the reverse transition independently. Inspect code paths, recovery, shared
  rules and tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/interoperability.md`.

### Shared positioning and timing -- `shared-pnt`

#### define-pnt

- Serves: `shared-pnt` -- [Shared positioning and timing](../design/spec.md#c13---shared-positioning-navigation-and-timing)
- Agent status: CLEAR
- Requires: `audit-contracts`
- Dependencies: none.
- User-visible outcome: Two platforms can interpret the same versioned synthetic PNT stream.
- Scope boundary: P3 observation, estimator, calibration and independent reference inputs. Defer
  general estimator work.
- Data and artifact paths: `contracts/p3/`, `src/hsn_kit/pnt/`, `tests/pnt/`.
- Execution path: Specify `pnt_solutions.parquet`, epochs, scales, frame, velocity, age, mode,
  integrity, uncertainty and permissions. Adapt to two platform types and retain flagged rows.
- Acceptance gates: Round-trip sign, units, epoch and flags. Reject self-reference and unsupported
  rights. Missing references, stale ephemeris and invalid observations cannot establish accuracy.
- Documentation target: `docs/impl/current/pnt.md`.

#### report-p3

- Serves: `shared-pnt` -- [Shared positioning and timing](../design/spec.md#c13---shared-positioning-navigation-and-timing)
- Agent status: CLEAR
- Requires: `define-pnt`, `audit-profiles`
- Dependencies: none.
- User-visible outcome: A P3 reviewer can distinguish timing from position error at one epoch.
- Scope boundary: Synthetic comparison to held-out truth. No bench or signal authority.
- Data and artifact paths: `tests/fixtures/p3/`, `$DATA_DIR/p3/<run-id>/`.
- Execution path: Run both adapters with frozen age and outage limits. Score availability,
  continuity, reacquisition and residuals. Record expected and observed values, class, traces and
  missing physical evidence.
- Acceptance gates: Both yield 5 m from (3,4,0) and 20 ns absolute from -20 ns. Remove clock truth
  and require indeterminate timing with verified position intact. Isolate LEO contribution.
- Documentation target: `docs/impl/current/pnt.md`.

#### audit-pnt

- Serves: `shared-pnt` -- [Shared positioning and timing](../design/spec.md#c13---shared-positioning-navigation-and-timing)
- Agent status: CLEAR
- Requires: `report-p3`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of shared positioning and
  timing.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of shared positioning and timing.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/pnt.md`.
- Execution path: Trace each requirement to a check and an observed result. Replace clock truth with
  the tested clock and inspect both platform outputs. Inspect code paths, recovery, shared rules and
  tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/pnt.md`.

### Open adapter conformance -- `adapter-conformance`

#### check-adapters

- Serves: `adapter-conformance` -- [Open adapter conformance](../design/spec.md#c15---open-adapter-conformance)
- Agent status: CLEAR
- Requires: `audit-monitoring`, `audit-relays`, `audit-providers`, `audit-pnt`
- Dependencies: none.
- User-visible outcome: A contributor can test a provider without an account or evaluator changes.
- Scope boundary: Offline P1-P4 contracts. No executable partner plugins.
- Data and artifact paths: `contracts/adapters/`, `src/hsn_kit/conformance/`, `tests/conformance/`.
- Execution path: Expose CLI and Make checks with synthetic traces, schemas, manifests, expected
  results and error codes. Validate methods, capabilities, versions, clocks, rights and units across
  catalogue, operator, receiver, sensor and consumer roles.
- Acceptance gates: Accept one valid example per programme. Reject each incompatible major,
  milliseconds tagged as seconds, missing scope and conflicting IDs before publication. Preserve the
  working adapter.
- Documentation target: `docs/impl/current/conformance.md`.

#### exchange-bundles

- Serves: `adapter-conformance` -- [Open adapter conformance](../design/spec.md#c15---open-adapter-conformance)
- Agent status: RUN NEEDED
- Requires: `check-adapters`, `audit-workspace`
- Dependencies: Disposable permission store and synthetic recipients.
- User-visible outcome: Custodians can test permitted replay and redacted summaries for P1 and P3.
- Scope boundary: Synthetic restricted exchange. No real partner files.
- Data and artifact paths: `src/hsn_kit/conformance/`, `tests/integration/`, `$DATA_DIR/exchange/<run-id>/`.
- Execution path: Check programme, recipient, operation, artifacts and validity against current
  grants on import and export. Reopen full bundles offline for two consecutive ISLs and P3 solution
  plus truth at 5 m and 20 ns.
- Acceptance gates: Run `make test-integration`. Summaries retain hop count and simulation label or
  errors and synthetic origin. Scan all files and manifest for withheld IDs, traces, observations
  and truth. Mark replay unavailable. Expired, self-issued or P1-only grants for P3 cannot publish
  or overwrite.
- Documentation target: `docs/impl/current/conformance.md`.

#### audit-adapters

- Serves: `adapter-conformance` -- [Open adapter conformance](../design/spec.md#c15---open-adapter-conformance)
- Agent status: CLEAR
- Requires: `exchange-bundles`, `verify-reader`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of open adapter conformance.
- Dependencies: Fresh reviewer with a different model or reasoning effort and the complete group evidence.
- User-visible outcome: Contributors can verify the limits of open adapter conformance.
- Scope boundary: Review both lanes and the complete capability. Exclude new features.
- Data and artifact paths: Group diff, fixtures, tests, records and `docs/impl/current/conformance.md`.
- Execution path: Trace each requirement to a check and an observed result. Search summaries for
  hidden identifiers and repeat a grant after revocation. Inspect code paths, recovery, shared rules
  and tests for misleading passes.
- Acceptance gates: Run `make ci-release` on the audited content. Require separate passing spec and
  quality verdicts, reproductions and verified fixes.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/conformance.md`.

### First release acceptance -- `release-verification`

#### measure-comparison

- Serves: `release-verification` -- [First release acceptance](../design/spec.md#first-release-acceptance)
- Agent status: RUN NEEDED
- Requires: `budget-host`
- Dependencies: Named host, isolated service and offline browser.
- User-visible outcome: Operators know the resource envelope of a bounded offline run.
- Scope boundary: Preflight, streaming and cold comparison. No extrapolation.
- Data and artifact paths: `src/hsn_kit/results/`, `tests/heavy/`, `$DATA_DIR/performance/<run-id>/`.
- Execution path: Reject excess demand before allocation. Filter conservatively and stream by time
  and object. Register and run `make test-heavy TESTS=tests/heavy/test_comparison.py`. Record peak
  memory, bytes and both elapsed times. Measure one high-miss run difference with its cause replays
  and storage.
- Acceptance gates: Compare first ten objects at first two sites with unfiltered events. Fail on
  lost events, materialised site tensor, exceeded limits or missing measurements. Preserve
  unsuccessful traces.
- Documentation target: `docs/impl/current/release.md`.

#### run-reference

- Serves: `release-verification` -- [Reference run](../design/spec.md#reference-run)
- Agent status: RUN NEEDED
- Requires: `audit-workspace`
- Dependencies: Frozen fixture manifests and pinned runners on the declared host.
- User-visible outcome: A second planner sees every reference fixture pass or fail from one offline
  command.
- Scope boundary: `hsn-kit reference` over F1-F6. No new evaluator logic.
- Data and artifact paths: `src/hsn_kit/reference/`, `src/hsn_kit/cli.py`, `tests/reference/`,
  `tests/heavy/`.
- Execution path: Run each requested manifest through its owning evaluator and print expected,
  observed, verdict and evidence path. Run engine-free fixtures in ordinary CI and engine fixtures
  through `make test-heavy TESTS=tests/heavy/test_reference.py`.
- Acceptance gates: The overall result is the worst fixture status and the exit code is zero only for
  `pass`. An absent engine reports `not_run`, never `pass`.
- Documentation target: `docs/impl/current/release.md`.

#### verify-release

- Serves: `release-verification` -- [First release acceptance](../design/spec.md#first-release-acceptance)
- Agent status: RUN NEEDED
- Requires: `audit-adapters`, `measure-comparison`, `run-reference`, `run-decision-gate`, `acquire-group`
- Dependencies: Isolated compatible host and permitted local inputs.
- User-visible outcome: Maintainers can reproduce the release on a clean host.
- Scope boundary: End-to-end acceptance, portability, recovery and cleanup. Exclude distribution.
- Data and artifact paths: `tests/integration/`, `make/`, `$DATA_DIR/release/<run-id>/`.
- Execution path: Test clean install, upgrade and restoration. Run the five-step walkthrough via
  CLI, API and offline browser. Bind every acceptance row to manifests, pins, audits and
  controls. Remove temporary paths and register heavy and disposable adapter checks.
- Acceptance gates: Run `make ci-full` and `make quality`. Require all three engines, both F4 modes,
  loaded check, F6, the tipping-point, run-difference and cost controls on F2 and F5, the reference
  command, the recorded decision gate, four
  passing reports, second adapter and P1/P3 permissions. Exercise invalid import,
  cancellation, stale lease and restricted export. Compare canonical results excluding execution IDs
  and wall times. Fail on skips or changed prior outputs.
- Documentation target: `docs/impl/current/release.md`.

#### review-release-spec

- Serves: `release-verification` -- [First release acceptance](../design/spec.md#first-release-acceptance)
- Agent status: CLEAR
- Requires: `clear-materials`
- Dependencies: Fresh reviewer with different model or effort and authorised access.
- User-visible outcome: Maintainers can see evidence for every release row.
- Scope boundary: Independent spec review. Keep physical milestones separate.
- Data and artifact paths: Full group diff, release inventory and records.
- Execution path: Trace the acceptance matrix to actual outputs and test a counterexample per claim.
  Verify all upstream audits. Reproduce one negative per programme.
- Acceptance gates: Record a spec verdict with evidence and hold release for any unverified row or
  weakened requirement.
- Documentation target: `docs/impl/current/release.md`.

### Engineering qualification -- `engineering-qualification`

#### define-qualification

- Serves: `engineering-qualification` -- [C16](../design/spec.md#configuration-and-evidence)
- Agent status: CLEAR
- Requires: `audit-contracts`
- Dependencies: none.
- User-visible outcome: Engineers can freeze comparable builds and a test plan independently of
  partner names.
- Scope boundary: Definitions, validation and synthetic records only. Defer selection and reports.
- Data and artifact paths: `contracts/qualification/`, `src/hsn_kit/contracts/`, `tests/fixtures/qualification/`.
- Execution path: Declare immutable build, service, host, station, instrument, trial, report and
  disposition records. Include effective unit and lot history, controlled variables, evidence
  context, rights and dependency edges. For model checks, bind the prediction, observable,
  comparison rule and evidence owner before inspecting observations. Link later observations and
  distinguish fitting trials from independent checks.
- Acceptance gates: Round-trip two revisions. Distinguish renamed labels from replacements. Reject
  conflicting IDs, unknown major versions and unstated units. Require new evaluation on changed
  limits. Preserve failed attempts. An absent measurement leaves the prediction reproducible. Reject
  a fitting trial offered as independent validation.
- Documentation target: Schema and migration examples in `docs/impl/current/qualification.md`.

#### select-retests

- Serves: `engineering-qualification` -- [C16 impact](../design/spec.md#selecting-retests-after-a-change)
- Agent status: CLEAR
- Requires: `define-qualification`
- Dependencies: none.
- User-visible outcome: A test lead can explain every affected unit and check before booking another
  trial.
- Scope boundary: Dependency traversal and applicability only. No automatic approval.
- Data and artifact paths: `src/hsn_kit/qualification/`, `tests/qualification/`.
- Execution path: Resolve as-built history at cutoff, compare revisions and propagate direct and
  transitive changes. Keep all reason paths, deduplicate retests and identify unmatched controls and
  missing evidence.
- Acceptance gates: For the C16 component substitution select only 03 and 04 for thermal retest.
  Require review on a broken map, cycle or expired evidence. Retain known retests. A replacement
  cannot inherit eligibility under an unchanged label.
- Documentation target: Selection rules in `docs/impl/current/qualification.md`.

#### qualify-switching

- Serves: `engineering-qualification` -- [C16 mobile switching](../design/spec.md#profile-a---mobile-multi-constellation-terminal)
- Agent status: CLEAR
- Requires: `define-qualification`, `audit-providers`
- Dependencies: none.
- User-visible outcome: A mobility engineer can isolate a directional interruption on a matched journey.
- Scope boundary: Profile A replay. No radio control or operator qualification.
- Data and artifact paths: `src/hsn_kit/qualification/`, `tests/fixtures/qualification/mobility/`.
- Execution path: Reuse C04 and C12 events. Align route, attitude, obstructions, mounting and
  traffic across both individual services and transitions. Report per-segment loss, gaps, readiness,
  payload timing and goodput.
- Acceptance gates: Three seconds passes and five fails under a four-second limit. A pooled mean or
  a missing reverse case cannot pass. Preserve satellite handovers separately.
- Documentation target: Matched journey checks in `docs/impl/current/qualification.md`.

#### qualify-local-build

- Serves: `engineering-qualification` -- [C16 local assembly](../design/spec.md#profile-b---local-production-of-an-existing-geo-terminal)
- Agent status: CLEAR
- Requires: `define-qualification`
- Dependencies: none.
- User-visible outcome: A quality lead can compare local assembly with a reference and identify a
  limiting station.
- Scope boundary: Profile B offline production evidence only. Exclude factory control and live transfers.
- Data and artifact paths: `src/hsn_kit/qualification/`, `tests/fixtures/qualification/lots/`.
- Execution path: Compare reference units across stations and critical characteristics. Freeze the
  cohort, trace substitutions and rework, count first and final outcomes and compare station cycle
  times and throughput with shift targets.
- Acceptance gates: Require 80% first-pass yield and 90% final acceptance on the ten-unit case. Fail
  the 85% first-pass target despite rework. Duplicate attempts have no effect. Exercise calibration
  drift, missing attempts, pending units and empty lots. Withhold restricted drawings and flag
  unverifiable equivalence for a summary-only partner.
- Documentation target: Lot accounting in `docs/impl/current/qualification.md`.

#### qualify-motion

- Serves: `engineering-qualification` -- [C16 stability](../design/spec.md#profile-c---stability-of-a-moving-terminal)
- Agent status: CLEAR
- Requires: `define-qualification`
- Dependencies: none.
- User-visible outcome: An engineer can detect stability regressions hidden by average availability.
- Scope boundary: Profile C fixed-service replay only. Exclude causal attribution across
  uncontrolled trials.
- Data and artifact paths: `src/hsn_kit/qualification/`, `tests/fixtures/qualification/motion/`.
- Execution path: Align route, attitude, link and receipt events against a common clock. Segment by
  motion and visibility. Preserve gaps, censored recoveries, rates and longest known outage.
- Acceptance gates: Reproduce 592 versus 594 available seconds over 600. Fail the six-second event
  at a five-second maximum. Check truncated recovery, incomplete logging and a changed route.
- Documentation target: Outage definitions in `docs/impl/current/qualification.md`.

#### qualify-module

- Serves: `engineering-qualification` -- [C16 module](../design/spec.md#profile-d---affordable-timing-and-positioning-module)
- Agent status: CLEAR
- Requires: `qualify-local-build`, `audit-pnt`
- Dependencies: none.
- User-visible outcome: Module engineers can compare two hosts and the cost per accepted unit.
- Scope boundary: Profile D synthetic integration and cohort analysis. No certification.
- Data and artifact paths: `src/hsn_kit/qualification/`, `tests/fixtures/qualification/module/`.
- Execution path: Extend C13 checks with host limits, startup, drift, reacquisition, flags and power
  by mode and temperature. Interrupt the normal synchronisation input while keeping the independent
  calibrated reference running on both hosts. Use profile B cohort data for cost.
- Acceptance gates: Require separate 80 ns pass and 120 ns failure at 100 ns. Remove timing truth
  without losing position evidence. Require 900/9 = 100, withhold cost on empty or incomplete inputs
  and invalidate a replaced host.
- Documentation target: Host and cost limits in `docs/impl/current/qualification.md`.

#### report-qualification

- Serves: `engineering-qualification` -- [C16](../design/spec.md#c16---engineering-qualification-and-production-readiness)
- Agent status: RUN NEEDED
- Requires: `select-retests`, `audit-adapters`
- Dependencies: Disposable local service with synthetic rights and fixture checks.
- User-visible outcome: A reviewer can inspect and replay the evidence behind a retest recommendation.
- Scope boundary: Shared CLI, API, publication and disposition. Defer combined profile verification.
- Data and artifact paths: `src/hsn_kit/qualification/`, `tests/integration/`, `$DATA_DIR/qualification/<run-id>/`.
- Execution path: Reuse versioned import, run store, permissions and publication. Expose JSON and
  CSV, paired outcomes, negative results, failed attempts and missing stages. Bind reviewer
  decisions and corrective actions to immutable scope and digest. For
  [later measurements](../design/spec.md#when-measurements-arrive), match conditions, calibration
  and time bases before recording a linked evaluation with the signed residual and uncertainty.
  Score agreement and product limits separately.
- Acceptance gates: Run `make test-integration`. Check CLI/API parity, duplicate import, crash
  before commit, late correction, superseded decisions, reopened field incident and expired access.
  Preserve prior results. Deny unauthorised reuse and export. Flag affected recommendations for
  review on disagreement. Incomplete observations cannot establish agreement. A product check
  without a prediction can still report its measured result.
- Documentation target: Report and replay commands in `docs/impl/current/qualification.md`.

#### export-measurement-draft

- Serves: `engineering-qualification` -- [When measurements arrive](../design/spec.md#when-measurements-arrive)
- Agent status: CLEAR
- Requires: `define-qualification`, `audit-evaluations`
- Dependencies: none.
- User-visible outcome: A test lead receives a frozen model prediction as a draft test plan.
- Scope boundary: Draft export from a C10 tipping-point result. The draft has no authority.
- Data and artifact paths: `src/hsn_kit/qualification/`, `tests/qualification/`.
- Execution path: Export the prediction, model and build revisions, bracket, observable, units and
  required uncertainty, linked to the source report digest.
- Acceptance gates: The F5 bracket gives a draft for loss-to-resumed service in each switch direction
  with offered load and an expanded uncertainty (k = 2) below 0.5 s. A draft cannot be used as an
  approved plan, and an edit after observations creates a new evaluation.
- Documentation target: `docs/impl/current/qualification.md`.

#### verify-qualification

- Serves: `engineering-qualification` -- [C16 evaluation](../design/spec.md#evaluation-and-limits)
- Agent status: RUN NEEDED
- Requires: `qualify-switching`, `qualify-motion`, `qualify-module`, `report-qualification`, `export-measurement-draft`
- Dependencies: Isolated offline service and synthetic fixtures.
- User-visible outcome: A second engineer can reproduce all four reports after changing partners.
- Scope boundary: Cross-profile verification only. Keep actual lot release outside the software.
- Data and artifact paths: `tests/integration/`, `$DATA_DIR/qualification/<run-id>/`.
- Execution path: Run `make test-integration` through normal entry points. Reopen permitted bundles
  with an independent reader. Apply a changed host, firmware and supplier separately and compare the
  retest lists with frozen expected sets. Withhold the profile D trace, then supply the wrong host
  and finally the matching synthetic replay.
- Acceptance gates: Reconcile every positive and negative control, scopes, times and counts with
  zero missed mandatory checks. Withheld evidence must be explicit. No physical approval from
  synthetic input. Only the matching trace can resolve the replay comparison. Require a +15 ns
  residual against the 80 ns prediction to fail agreement at 10 ns while the 95 ns peak passes the
  100 ns ceiling. Reproduce the original prediction unchanged.
- Documentation target: Reproduction guide in `docs/impl/current/qualification.md`.

#### audit-qualification-spec

- Serves: `engineering-qualification` -- [C16](../design/spec.md#c16---engineering-qualification-and-production-readiness)
- Agent status: CLEAR
- Requires: `verify-qualification`, `review-qualification-pilot`
- Dependencies: Fresh reviewer with different model or reasoning effort and permitted evidence.
- User-visible outcome: Engineers can see which execution and time-saving claims have evidence.
- Scope boundary: All C16 profiles and exclusions. Defer code quality verdict.
- Data and artifact paths: C16 records, fixtures and `docs/impl/current/qualification.md`.
- Execution path: Independently trace each requirement and counterexample through the reports.
  Substitute a partner while preserving its label. Recheck pilot conclusions against the manual
  baseline.
- Acceptance gates: Require reproducible results, missing rights denied and unsupported savings
  withheld. Keep omitted requirements open.
- Documentation target: Spec verdict and evidence in the task record.

#### audit-qualification

- Serves: `engineering-qualification` -- [C16](../design/spec.md#c16---engineering-qualification-and-production-readiness)
- Agent status: CLEAR
- Requires: `audit-qualification-spec`
- Group audit: Use a fresh reviewer with a different model or effort for [both audits](../guide/delivery.md#independent-group-audits).
- Dependencies: Independent reviewer with full group diff and spec verdict.
- User-visible outcome: Teams can rely on scoped test recommendations and preserved history.
- Scope boundary: Entire qualification group. Exclude production sign-off.
- Data and artifact paths: Group diff, test evidence and task records.
- Execution path: Verify spec fixes and inspect dependency coverage, unit lineage, uncertainty,
  access revocation, restoration and tests for false passes.
- Acceptance gates: Run `make ci-release` on audited contents. Require separate passing spec and
  quality verdicts and verified fixes.
- Documentation target: Index `docs/impl/current/qualification.md` under [Areas](current.md#areas)
  and record both verdicts.

## Human-Assisted Tasks

### Scenario contracts -- `scenario-contracts`

#### decide-contract-source

- Serves: `scenario-contracts` -- [Candidate libraries](../design/spec.md#candidate-libraries)
- Agent status: HUMAN-GATED
- Requires: `spike-ss-common`
- Dependencies: Owner decides. Agent presents the spike recommendation and the AGENTS.md change it
  would need.
- User-visible outcome: Contributors know which source defines contracts before the first contract
  task.
- Scope boundary: Contract-source decision only. No contract code.
- Data and artifact paths: Task record and, on adoption, AGENTS.md.
- Execution path: Agent summarises the spike evidence and drafts the AGENTS.md wording. Owner chooses
  hand-written JSON Schema with Pydantic or `ss-common` generation.
- Acceptance gates: Record the owner's choice and scope. Adoption updates the `contracts/` rule in
  AGENTS.md in the same change. Silence or a proposal keeps `define-draft` waiting.
- Documentation target: Record the decision and update `docs/impl/current/contracts.md`.

### Reference profiles -- `reference-profiles`

#### freeze-profiles

- Serves: `reference-profiles` -- [Reference profiles](../design/spec.md#reference-experiments)
- Agent status: BLOCKED BY HUMAN
- Dependencies: Engineering reviewer supplies the profile decisions. Agent checks completeness.
- User-visible outcome: Reviewers agree inputs, expected results and host limits before scoring.
- Scope boundary: F1-F3, F5, fixed link and P1-P4 software controls. Defer orbital, F4 and
  performance pins.
- Data and artifact paths: `tests/fixtures/profiles/` and the task record.
- Execution path: Agent prepares fixture descriptions from the specification including P3 age and
  outage limits. Engineering reviewer freezes digests, expected results, tolerances, cutoffs, seeds,
  named hardware and resource limits. Identify assumptions and synthetic replay origins. Use
  independently derived expectations for software checks without waiting for terminal logs, field
  limits or factory records.
- Acceptance gates: Reject empty controls, missing numeric limits and implicit field claims. Require
  each approved manifest before scoring or changing its case.
- Documentation target: Record the decision and update `docs/impl/current/profiles.md`.

#### freeze-f6

- Serves: `reference-profiles` -- [F6](../design/spec.md#f6---computed-contacts-drive-the-decision)
- Agent status: BLOCKED BY HUMAN
- Requires: `derive-f6`
- Dependencies: Engineering reviewer signs the F6 manifest. Agent supplies the derived values.
- User-visible outcome: F6 expectations exist before any engine or queue result is inspected.
- Scope boundary: F6 geometry, windows, margins, policy, counts and verdicts. Defer engine pins.
- Data and artifact paths: `tests/fixtures/profiles/f6/` and the task record.
- Execution path: Agent presents the closed-form windows, margins, served bursts and the spec counts.
  Reviewer checks the frame, constants, start state and three-decimal assumed windows and freezes
  the manifest digest.
- Acceptance gates: Require 900, 900, 1200, the removal control at 1100 and the assumed hybrid at 915
  in the signed manifest. Reject a margin under 30 s or rounded assumed windows.
- Documentation target: Record the decision and update `docs/impl/current/profiles.md`.

### Primary orbital calculations -- `orbital-geometry`

#### freeze-orbits

- Serves: `orbital-geometry` -- [Primary orbital calculations](../design/spec.md#c02---primary-orbital-calculations)
- Agent status: BLOCKED BY HUMAN
- Requires: `orbit-inputs`
- Dependencies: Engineering reviewer supplies permitted pins. Agent verifies completeness.
- User-visible outcome: Orbit reviewers have independent expectations before scoring.
- Scope boundary: Freeze C02 and C08 references including the common F4 LEO case. Defer network timings.
- Data and artifact paths: `tests/fixtures/orbits/`, `$DATA_DIR/orbits/<run-id>/`.
- Execution path: Agent drafts a manifest of Vallado near and deep cases, exact LEO, MEO and GEO
  examples and a non-grazing midnight pass. Reviewer records pins, frames, expected counts, complete
  rise/set pair, epochs, tolerances, refinement and host limits.
- Acceptance gates: Require sign-off on digests, reference vectors and numeric limits. Reject empty
  sets, absent permissions or looser thresholds without owner review.
- Documentation target: Record the decision and update `docs/impl/current/orbits.md`.

### Packet simulation -- `packet-simulation`

#### freeze-f4

- Serves: `packet-simulation` -- [Packet simulation](../design/spec.md#f4---integrated-orbital-path)
- Agent status: HUMAN-GATED
- Requires: `packet-contract`
- Dependencies: Engineering reviewer signs the manifest. Agent checks hashes against C02 and C08.
- User-visible outcome: The reviewer has a prospective test for both mobility modes.
- Scope boundary: Freeze F4 before inspecting outcomes.
- Data and artifact paths: `tests/fixtures/f4/` and task record.
- Execution path: Agent prepares both gateway orbits, epoch, sites, node order, link limits, grid,
  queues, seed, processing, tick, rates and injection. Reviewer checks traversal, contact
  predictions, host limits and numeric position, range, delay and transition tolerances.
- Acceptance gates: Require injection between openings outside both tolerances. Freeze B/R above two
  ticks, 120 s deadlines, intermediate samples and expected transitions. Reject infeasible paths or
  missing limits.
- Documentation target: Record the decision and update `docs/impl/current/packets.md`.

### Open adapter conformance -- `adapter-conformance`

#### verify-reader

- Serves: `adapter-conformance` -- [Open adapter conformance](../design/spec.md#c15---open-adapter-conformance)
- Agent status: BLOCKED BY HUMAN
- Requires: `check-adapters`
- Dependencies: Independent contributor supplies a second reader and sanitised results. Agent
  verifies comparison.
- User-visible outcome: A second contributor can reproduce F3 with a different implementation.
- Scope boundary: Independent offline compatibility only.
- Data and artifact paths: `tests/fixtures/conformance/` and task evidence.
- Execution path: Agent supplies examples and command. Contributor swaps reader, records revision
  and compares canonical keys, timestamps, units and counts to the original.
- Acceptance gates: Require 1140 timely, 1170 unique and 12 duplicates without evaluator changes.
  Missing comparison, proprietary dependency or mismatched units blocks acceptance.
- Documentation target: Record the decision and update `docs/impl/current/conformance.md`.

### First release acceptance -- `release-verification`

#### declare-decision-case

- Serves: `release-verification` -- [Product decision gate](../design/spec.md#product-decision-gate)
- Agent status: HUMAN-GATED
- Dependencies: Owner supplies a redacted decision case and an optional cost profile. Programme lead
  declares the realistic range and maximum step for each swept parameter. Agent prepares a template.
- User-visible outcome: The decision gate has a case, a cost profile or its absence and a frozen
  search coverage.
- Scope boundary: Inputs and declarations only. No measurement.
- Data and artifact paths: Private case under `$DATA_DIR/decision/<run-id>/` and redacted record.
- Execution path: Agent supplies the template with F6 as the fallback case. Owner and programme lead
  return the case, cost profile, ranges and steps, or record their absence.
- Acceptance gates: Record who decided and what scope. Without a case, record that S3 applies at
  release verification. Without a range, record that S2 stays open.
- Documentation target: Record the decision and update `docs/impl/current/release.md`.

#### measure-baseline

- Serves: `release-verification` -- [Product decision gate](../design/spec.md#product-decision-gate)
- Agent status: BLOCKED BY HUMAN
- Requires: `declare-decision-case`, `audit-profiles`
- Dependencies: An analyst who has not used HSN Kit, or an engineering reviewer who has not when none
  is supplied, times the manual workflow. A different engineering reviewer freezes the reference
  evaluation. Agent prepares sealed inputs.
- User-visible outcome: The owner has a manual baseline and a frozen reference evaluation for the
  same case.
- Scope boundary: Manual baseline and reference evaluation only. No HSN Kit use by the analyst.
- Data and artifact paths: `$DATA_DIR/decision/<run-id>/` and the task record.
- Execution path: The reviewer freezes expected verdicts, failing devices and expired observations.
  The analyst answers the case with catalogue pages, a separate orbit tool and a spreadsheet and
  records elapsed working time, verdicts and misses.
- Acceptance gates: Reject an analyst who saw the expected values or produced the reference
  evaluation. Missing timing or reference keeps the gate open.
- Documentation target: Record the decision and update `docs/impl/current/release.md`.

#### budget-host

- Serves: `release-verification` -- [First release acceptance](../design/spec.md#first-release-acceptance)
- Agent status: HUMAN-GATED
- Requires: `audit-workspace`
- Dependencies: Engineering lead signs the envelope. Agent validates the fixture.
- User-visible outcome: A maintainer can decide if a cold comparison fits a host.
- Scope boundary: Fix performance limits before measuring. No regional promises.
- Data and artifact paths: `tests/fixtures/performance/` and task record.
- Execution path: Agent drafts a 24 h case with 100 objects, 10 sites, 10 s output and independent
  event search, and a high-miss run difference. Lead records host, pins, memory, disk,
  submission-to-publication and opening-to-first-frame budgets, and replay-count, storage and time
  limits for the high-miss run difference.
- Acceptance gates: Require numeric limits for both cases, hardware identity and brute-force subset
  before scoring. Missing limits keep the gate open.
- Documentation target: Record the decision and update `docs/impl/current/release.md`.

#### authorise-sources

- Serves: `release-verification` -- [First release acceptance](../design/spec.md#first-release-acceptance)
- Agent status: HUMAN-GATED
- Requires: `audit-inputs`
- Dependencies: Custodian documents permissions. Agent rehearses offline.
- User-visible outcome: An operator knows which group and independent snapshot may be used.
- Scope boundary: Acquisition, storage and offline rights only. No redistribution.
- Data and artifact paths: Private references under `$DATA_DIR/acquisition/<run-id>/` and redacted record.
- Execution path: Agent supplies checklist. Custodian identifies sources, group, cutoff, operations,
  retention, expiry and operator. Check current provider terms, cadence and review requirements.
- Acceptance gates: Require explicit scope for both sources. Missing terms, credentials in artifacts
  or uncertain scope block access.
- Documentation target: Record the decision and update `docs/impl/current/release.md`.

#### acquire-group

- Serves: `release-verification` -- [First release acceptance](../design/spec.md#first-release-acceptance)
- Agent status: HUMAN-GATED
- Requires: `authorise-sources`
- Dependencies: Named operator executes. Agent verifies redacted evidence without credentials.
- User-visible outcome: A planner can compare an authorised complete group with an independent
  snapshot offline.
- Scope boundary: One authorised operator check. Never contact providers in CI.
- Data and artifact paths: `$DATA_DIR/acquisition/<run-id>/` and sanitised record.
- Execution path: Operator runs approved due-refresh and import under recorded limits. Capture
  counts, exclusions, hashes, restrictions and cutoff. Freeze point comparison, refresh under policy
  and replay disconnected.
- Acceptance gates: Require complete group, independent snapshot and unchanged pinned result. Stop
  on suspension, lost IDs, missing inputs or silent replacement. Document retries.
- Documentation target: Record the decision and update `docs/impl/current/release.md`.

#### replay-decision

- Serves: `release-verification` -- [First release acceptance](../design/spec.md#first-release-acceptance)
- Agent status: BLOCKED BY HUMAN
- Requires: `audit-workspace`
- Dependencies: Second planner returns observations. Agent reconciles them to logs.
- User-visible outcome: A second planner can explain the decision without manual joins.
- Scope boundary: Independent offline walkthrough only.
- Data and artifact paths: `$DATA_DIR/walkthrough/<run-id>/` and task evidence.
- Execution path: Agent supplies sealed cases. Planner predicts F1-F3 and F5, runs four policies,
  follows a missed product to source, changes one rate and checks model labels.
- Acceptance gates: Require identical 1200 keys, 900/700/1200/1160 timely and all 40 misses by burst
  and device. Record bottleneck and effect of the change. Reject manual joins or unjustified
  economic or field claims.
- Documentation target: Record the decision and update `docs/impl/current/release.md`.

#### run-decision-gate

- Serves: `release-verification` -- [Product decision gate](../design/spec.md#product-decision-gate)
- Agent status: BLOCKED BY HUMAN
- Requires: `measure-baseline`, `run-reference`, `replay-decision`
- Dependencies: A planner who did not build HSN Kit runs the case, a second planner reproduces it and
  the owner records decision impact. Agent reconciles results to the reference evaluation.
- User-visible outcome: The owner sees whether the product meets its value threshold and which stop
  rules apply.
- Scope boundary: Success threshold and stop rules S1-S4. A failed gate never withholds verified
  claims.
- Data and artifact paths: `$DATA_DIR/decision/<run-id>/` and the task record.
- Execution path: Time the shared deliverables against the baseline. Check the tipping bracket or
  `no_transition`, the C10 measurement priority and offline reproduction. For S2 sweep each owner case
  over the frozen range and step and compare computed with assumed windows. Read the S4 timebox start
  from the `pin-orekit` and `pin-hypatia` records. Evaluate S1-S4.
- Acceptance gates: Record completion within one working day, time against 50% of the baseline, missed
  devices and observations against the reference, the tipping bracket or `no_transition`, the C10
  measurement priority, reproduction and owner decision impact. Record each stop rule as triggered,
  open or clear with evidence. S2 stays open while a `not_run` or indeterminate interval remains.
- Documentation target: Record the decision and update `docs/impl/current/release.md`.

#### clear-materials

- Serves: `release-verification` -- [First release acceptance](../design/spec.md#first-release-acceptance)
- Agent status: HUMAN-GATED
- Requires: `verify-release`
- Dependencies: Project and data owners decide rights. Agent verifies the inventory.
- User-visible outcome: Recipients can distinguish permitted distribution from restricted inputs.
- Scope boundary: Inventory and rights only. No publication.
- Data and artifact paths: Inventory under `$DATA_DIR/release/<run-id>/` and redacted record.
- Execution path: Agent lists components including Hypatia dependencies, data, schemas, fixtures and
  derived results. Owners record provenance, licences, recipients, redaction and replay impact per
  item.
- Acceptance gates: Reject unlicensed material, concealed restrictions or false open distribution.
  Require explicit clearance of proposed contents.
- Documentation target: Record the decision and update `docs/impl/current/release.md`.

#### approve-release

- Serves: `release-verification` -- [First release acceptance](../design/spec.md#first-release-acceptance)
- Agent status: HUMAN-GATED
- Requires: `review-release-spec`
- Group audit: Use a fresh reviewer with a different model or reasoning effort for both
  [independent audits](../guide/delivery.md#independent-group-audits) of first release acceptance.
- Dependencies: Independent reviewer supplies quality verdict. Product owner decides. Agent checks
  revision and authority.
- User-visible outcome: The owner can approve or refuse the exact candidate.
- Scope boundary: Closing quality review and decision only. No tag, publication or trial authority.
- Data and artifact paths: Candidate digest, full diff, gate reports, clearance and task record.
- Execution path: Run `make ci-release` and `make quality`. Independently verify spec fixes, inspect
  code quality, migrations, packaging and recovery. Agent presents both verdicts, exclusions and
  skips. Owner checks independence and reproduces material claims.
- Acceptance gates: Require separate passing spec and quality verdicts, every acceptance gate and explicit
  owner approval for this revision separate from PR approval. Recheck fixes and renew the decision
  on change.
- Documentation target: Record both verdicts, index the verified page under
  [Areas](current.md#areas) and update `docs/impl/current/release.md`.

### Engineering qualification -- `engineering-qualification`

#### review-qualification-pilot

- Serves: `engineering-qualification` -- [C16 evaluation](../design/spec.md#evaluation-and-limits)
- Agent status: BLOCKED BY HUMAN
- Requires: `verify-qualification`
- Dependencies: Two engineering reviewers time their own work on synthetic cases. Agent prepares the
  inputs and a blank worksheet. No field or factory measurements are required.
- User-visible outcome: Programme leads can check whether targeted retest selection reduces
  preparation time.
- Scope boundary: Internal review method only. No live production release or economic estimate.
- Data and artifact paths: `tests/fixtures/qualification/`, sanitised observations in the task record.
- Execution path: Reviewers independently select affected checks manually before viewing the
  generated reports. Record preparation time, manual joins, missed checks and disagreements on
  equivalent cases. Include an incomplete dependency map.
- Acceptance gates: Verify both lists against the frozen reference and require no missed mandatory
  retest. Require review on missing mappings. Record slower or equal outcomes without claiming
  acceleration. Missing reviewer timings keep the pilot open. Restrict any speed claim to the tested
  workflow and cases.
- Documentation target: Method and limitations in `docs/impl/current/qualification.md`.

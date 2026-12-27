# HSN Kit Product Specification

**Hybrid Space Network Kit** for Satellite IoT infrastructure, simulation and experimental evidence

**Approved baseline, revision 11.** The owner approved the first-release boundary, architecture,
C01-C15, F1-F5 (F6 added in revision 11), acceptance criteria and exclusions. See the
[approval record](../impl/records/0001-project-identity-create-or-audit-spec.md#acceptance-evidence).
Revision 11 (2026-12-27) records the owner's
[decisions on disputed requirements and added outcomes](#owner-decisions-on-disputed-requirements-and-added-outcomes).
It adds F6, three C10 decision tools, an offline reference run, a product decision gate and a C16
measurement handoff. Four disputed requirements were kept.
The
[internal engineering extension](#c16---engineering-qualification-and-production-readiness) is a
draft for review. It covers qualification and pilot production across changing partners. No product
capability has shipped.

[Release boundary](#proposed-first-release) | [Reference experiments](#reference-experiments) |
[Capability examples](#candidate-capabilities) | [Decisions](#decisions-for-owner-review) |
[Current registry](#capability-registry)

## Purpose

An infrastructure planner needs to decide how many sensors a proposed satellite service can support,
where data will arrive late and whether adding a second network is worth the extra equipment. HSN
Kit follows each observation from the device to a usable product received by a consumer. Its primary
result is the fraction delivered correctly by deadline under stated conditions.

The assumed current workflow combines catalogue pages, separate orbital calculations and manual
reconciliation of traces. The owner has provided earlier constellation studies and an architecture
proposal, but no measured engineering cost, production traffic trace or approved service target. A
more accurate map alone cannot answer the delivery question.

The analyst must be able to change one assumption, rerun the same workload and explain the
difference. An engineer must be able to reproduce the result offline. A partner must be able to
supply a data or equipment adapter and check it against public examples without disclosing a
proprietary network.

Engineering teams also need to compare a candidate terminal or module with its reference build. They
need to isolate a regression, reuse valid evidence and decide what to retest before scaling
production. When a partner changes, show which checks and units are affected without rewriting the
test methodology.

### Owner walkthrough

1. Import two constellation snapshots, edit a site and elevation mask, select a time window and
   freeze a scenario. Inspect source dates, missing records and restrictions.
2. Compare each constellation separately and together. Inspect a contact gap, change the terminal
   switching assumption and see the time lost to reacquisition.
3. Compare one sensor stream on A, B and a switching terminal under F5 assumed service. Change the
   F2 rate and inspect every tested population. Compare predicted and observed queue waits in the
   loaded native F4 run. Inspect how a changed Orekit trajectory affects a Hypatia link and packet
   in the adapter run. Label the model behind each result. Replace the assumed windows with contacts
   computed from the frozen orbits in F6 and see whether a verdict changes. In F5, find the switch
   delay at which a device verdict changes.
4. Select one late or missing expected product. Follow its observation ID through buffering, transmission,
   relay, processing and consumer receipt. Identify the limiting stage or see precisely which
   evidence is missing. Compare two runs and read the cause of each changed outcome.
5. Export a permitted result bundle, refresh the source catalogue and replay the original run with
   the network disconnected. The original result and its assumptions must remain identifiable.

### Decision sources

| Source | Authority and consequence | Where it is evaluated |
| --- | --- | --- |
| Owner's constellation modelling brief | Known, synthetic and mixed fleets. Interactive entry, file import, periodic provider updates and visual comparison of one or more constellations. | C01-C07 |
| Owner's engine selection | Orekit 14 is primary. Brahe and Hypatia must both execute calculations in the initial design. | C02, C08, C09 |
| Owner's Satellite IoT objective | Size infrastructure against useful delivery and support four separate demonstration programmes. | C10-C14 |
| Owner's open ecosystem and English development rules | Interoperable contracts, partner participation and English engineering materials. | C15 and all interfaces |
| Prior design, `Constellation_Lab_Architecture.md`, 2026-12-26 | Source of C01-C14, the workstation architecture, examples and proposed staging. Its relevant decisions are restated here. No external file is needed to interpret them. | Release boundary and review decisions |
| Owner's internal engineering direction | Reusable qualification workflow for mobility, local assembly, stability in motion and precision modules. Partner identities belong in configuration. | C16, separate review |
| Owner's sequencing decision | Establish the scientific results first. Programme measurements can arrive later without delaying model verification. | [Scientific foundation](#scientific-foundation), F1-F5 and C16 |
| Repository policy and tooling | Govern development, review and task transitions. They establish the current implementation baseline. | Project identity and Capability Registry |

An explicit owner requirement takes precedence over an example or tool default. The repository name
is settled. Keep code, comments, identifiers, UI, schemas, fixtures, documentation and reports in
English. Use ASCII for repository text and generated output. Preserve original source bytes outside
tracked files and escape non-ASCII source data in textual exports where necessary.

## Design principles

- Keep geometry, physical link feasibility, operator eligibility, simulated service and measured
  outcomes separate. Report the strongest conclusion the inputs support.
- Freeze inputs before computation. A refresh may change a future run only through an explicit
  revision or a recorded promotion policy.
- Reuse one experiment definition for independent, hybrid and failure cases. Compare like units,
  clocks, hardware assumptions, traffic and observation windows.
- Treat an unknown result, a known outage and a missed observation deadline as different outcomes.
  Show the affected duration or count.
- Make every reported number traceable to its input, algorithm, version, denominator and evidence
  class. Store the reason for a failed comparison.
- Keep open contracts usable without a vendor account. Isolate partner data, physical controls and
  restricted signals from simulation.

## Scope

### Proposed first release

One Linux workstation or team server supports one trusted team, saved scenarios, a CLI, a local HTTP
API and an interactive browser workspace. After installation and authorised acquisition the
reference workflow runs offline. A user can run an orbital comparison without invoking packet
simulation.

| Release boundary | Included behaviour | Acceptance evidence |
| --- | --- | --- |
| First integrated example | A small, common synthetic LEO case runs in Orekit 14 and Brahe. A compatible native Hypatia case carries a tagged message. A consumer receipt or failure is traceable. | Actual engine manifests, state and event residuals, packet trace, route, message and product records. |
| First usable release | C01-C06, C08-C10 and C15. Include one scheduled provider of general perturbations (GP) data, manual edits, file import, a synthetic shell, point comparisons, hardware assumptions, infrastructure sizing, tipping-point search, run difference, conditional cost comparison, an offline reference run and export. | Repeatable examples below, F6 computed contacts, a bounded multi-site run, a full selected group import, an offline replay and the product decision gate record. |
| Programme support in that release | C11-C14 each have a versioned input, an executable simulated or replay example, a negative example and a claim report. | Four separately scored reports. A physical claim stays unverified until its own evidence exists. |
| First-release mobility | Run Hypatia with native mobility and with a validated Orekit trajectory adapter on the bounded F4 topology. | Separate traces and a controlled trajectory change that alters an observed link event and packet outcome. |
| Subsequent modelling | C07 regional estimates, additional providers, richer RF and storage models, and calibrated field profiles. | Each extension needs a named fixture and limitations before it is advertised. |
| Programme completion | Actual multi-ISL flight, operator-approved switching, a shared receiver and estimator bench, and a live monitoring product delivered to a user. | The four physical acceptance conditions in C11-C14. |

The initial release includes supported LEO, MEO and GEO orbit cases. Its packet profile is limited
to a tested synthetic LEO topology. Compare authorised snapshots of two independently identified
constellations. Each system retains its own membership and constraints. No commercial route, shared
gateway or cross-operator inter-satellite link (ISL) is inferred.

For the first decision, quantify additional timely observations and their distribution by device and
site. Withhold an economic recommendation without incremental equipment and operating costs, a
comparison period and an owner valuation. When a cost profile is supplied, report the cost per
additional timely observation without a recommendation. A second planner must reproduce the four F5
counts offline and locate all 40 misses without manually joining files.

Limit P1-P4 software acceptance to the named examples and counterexamples, including P4
environmental lookup and receipt registration. Defer other monitoring profiles, live integrations
and general estimator development. Each report identifies its missing physical evidence. Prove the
three runners and the observation ledger before adding presentation features.

### Scientific foundation

**Owner decision on sequencing (Option A).** Keep the existing release order. A planner should be
able to identify which assumption changes a design decision before a terminal, test route or
production lot is available. Use that result to tell the test team what to measure first. The
qualification pilot follows the scientific work.

| Question | Evidence required before proceeding | What remains open |
| --- | --- | --- |
| Do the calculations agree with independent expectations? | Freeze reference vectors, analytical examples, units, tolerances and expected failures before inspecting outputs. Check the orbital cases against published vectors and compare matched events across the two orbit engines. | Agreement between implementations cannot establish field accuracy. |
| Does a change propagate through the simulated system? | Run all three pinned engines. Reconstruct F4 from actual traces for the intact and cut native paths, loaded link, intact trajectory replay and shifted contact. Require the predicted failure in each negative control. | The loaded run checks one queue. It does not validate the full population sweep. |
| Which assumption changes the decision? | Check the F1 switching times, F2 workload, independent F3 receipt log and F5 policy outcomes against their frozen expectations. Identify the limiting device and the tested switch delays that change its verdict with the C10 tipping-point search. Compare F6 computed contacts with assumed windows. Preserve inputs and residuals for independent replay. | The service model needs comparison with authorised observations and the programme must set its own thresholds before field use. |

The sizing audit checks this evidence with programme measurement files absent. Stop the affected
scientific claim on an unexplained discrepancy beyond tolerance, a missing required trace or a
control that fails to detect its injected error. Preserve the failed run. Revising a model or limit
requires a new version and another comparison.

Delayed bench, field, flight or production data block only the claims that require them. Keep
working from the frozen cases. The independent reference data, actual engine runs, reviewer
decisions, host measurements and authorised catalogue checks remain mandatory at their respective
gates. A simulation cannot fill a gap in a measured record.

### Exclusions and alternatives

A spreadsheet can check the arithmetic examples. It cannot establish the origin of a route or
correlate independent engine outputs. A geometry-only application would answer the first part of the
walkthrough and leave the IoT decision unresolved. Begin with a bounded end-to-end example before
funding larger studies.

The first release excludes a hosted multi-tenant service, live control of terminals or spacecraft,
radio transmission, a universal air interface, reverse engineering operator protocols, automatic
capacity bonding, certified PNT, global continuous-coverage proofs and commercial service
guarantees. A provider agreement, flight opportunity or licence to redistribute data must come from
the appropriate party. These dependencies do not prevent synthetic work.

### Decisions for owner review

**Owner decision on engine coupling (Option B).** Orekit 14 supplies primary geometry and Brahe
independently checks the shared orbital case. The first release requires both `native_geometry` and
`orekit_replay` in Hypatia. The native integration remains the first example. Release also requires
proof that the adapter controls the simulator's mobility and link behaviour. Both modes produce
simulated packet evidence.

**Owner decision on partner participation (clarified Option A).** P1-P4 each require open contracts,
synthetic examples and offline conformance checks. The first release also requires controlled
exchange of partner data, restricted evidence bundles and redacted reports for P1 and P3. P2 and P4
retain their full software acceptance checks without a first-release requirement for restricted
partner exchange.

**Owner decision on programme acceptance (Option A).** Each of P1-P4 must independently pass its
C11-C14 software checks. Run the named simulation or replay and its negative control from versioned
inputs. Each report must show the expected and observed outcomes, evidence class and trace
references for both cases. A negative control passes when the software correctly identifies the
specified failure or uncertainty. Flight, hardware, bench and live delivery demonstrations remain
separate physical milestones.

**Owner decision on sizing evidence (Option A).** The first release requires F2 and F5 sizing under
assumed service plus one matched, loaded native Hypatia check in F4. This checks contention on one
link. It confers no packet-level validation on the population limits or switching policies.

**Owner decision on visualisation (Option B).** The first usable release includes both an
interactive 2D map and an interactive CesiumJS 3D globe. Both work offline and share the timeline,
comparison table, evidence inspection and export in C06.

**Owner decision on workload (Option A).** Use the one-hour synthetic environmental telemetry
workload in [F2](#f2---workload-and-capacity) as the first-release sizing baseline. Compare all four
F5 policies against the same 1,200 observations. Real traffic traces and additional monitoring
workloads are deferred. Retain F2 for regression when calibrated workloads become available. Its 99%
threshold is a fixture value. Field capacity claims require separate calibration and an agreed
service target.

**Owner decisions on delivery targets and device minimum (Option B for each).** F2 and F5 require at
least 99% timely delivery overall and at least 90% for each device. Each device must deliver at
least 11 of its 12 observations by deadline. Other workloads may configure a different device
minimum. Freeze both targets before comparing alternatives.

#### Owner decisions on disputed requirements and added outcomes

Each promise was checked against the planner's delivery question. The owner kept four disputed
requirements and added seven outcomes.

| ID | Requirement and source | Impact on the delivery decision | Options | Recommended | Owner decision |
| --- | --- | --- | --- | --- | --- |
| R1 | Hypatia `orekit_replay` as a release gate. Engine coupling decision above and C09. | No F5 number depends on it. Upstream Hypatia derives mobility from TLE and SGP4 inside its generator and does not document a replacement, so the adapter changes the simulator. | Defer or keep | Defer and keep the native F4 runs | Keep as a release gate |
| R2 | CesiumJS globe in the first usable release. Visualisation decision above and C06. | Adds no decision number. Helps explain relay geometry to non-specialists. | Defer or keep | Defer | Keep both views |
| R3 | C11-C13 programme reports in the first release. Programme acceptance decision above. | P1-P3 have no partner data yet. P3 PNT accuracy does not affect delivery. C14 is the delivery ledger. | Move C11-C13 to a programme group or keep | Move | Keep all four |
| R4 | P1 and P3 controlled partner exchange. Partner participation decision above and C15. | No custodian or real exchange is named. Offline conformance already lets a partner test an adapter. | Defer until a custodian asks or keep | Defer | Keep |
| E1 | Computed contacts drive sizing. Missing from rev 10. | Orbit results never reached a release verdict. F5 uses assumed windows. | Add, defer or skip | Add | Added as [F6](#f6---computed-contacts-drive-the-decision) |
| E2 | Tipping-point search. The scientific foundation asks which assumption changes the decision. | Finding the verdict-changing value was manual. | Add, defer or skip | Add | Added to [C10](#c10---satellite-iot-infrastructure-sizing) |
| E3 | Cost per additional timely observation. The purpose asks whether a second network is worth the equipment. | No output existed even with complete costs. | Add, defer or skip | Add | Added to C10, withheld without complete inputs |
| E4 | Run difference and miss causes. The purpose asks the analyst to explain a changed result. | Explaining a difference depended on manual joins. | Add, defer or skip | Add | Added to C10 |
| E5 | Draft measurement request from a tipping point. The sequencing decision asks the science to direct measurement. | The model-to-test handoff was manual. | Add, defer or skip | Add to C16 | Added to [C16](#when-measurements-arrive) without a release prerequisite |
| E6 | One-command offline reference run. Owner walkthrough. | A second planner needed many separate commands. | Add, defer or skip | Add | Added as the [reference run](#reference-run) |
| G1 | Product success threshold and stop rules. None in rev 10. | Correctness gates could not show value or stop spending. | Full gate, science only or skip | Full gate | Added as the [product decision gate](#product-decision-gate) |

The owner also decided these details of the added outcomes:

- F6 is a concrete closed-form fixture with frozen geometry, windows and margins.
- An in-tolerance engine difference that flips an aggregate, device or combined verdict is
  `indeterminate` with reason `model_sensitivity`.
- The tipping-point search validates its tested values, reports failed values as `not_run`,
  preflights the whole sweep, accepts `no_transition` and has a non-monotonic control.
- `switch_delay` is a cause only when a rerun with the link ready at the switch request saves the observation.
- The cost comparison reports gain bounds when some observations are only possibly timely.
- The workspace shows run differences and sweeps in the C06 evidence view.
- The reference command belongs to release verification.
- The decision gate times identical deliverables, names its owners and fallbacks, and counts S2
  evidence only from owner-supplied cases with frozen search coverage. S3 triggers when no decision
  case exists.

Keeping R1-R4 leaves the engine, visualisation, programme and partner decisions above unchanged.
Their recorded cost lets stop rules S1-S4 revisit them with evidence.

The product owner decides the release boundary. Engineering reviewers verify feasibility and
fixtures. Data custodians and partners decide permissions for their resources. The specification
grants no authority to publish, spend, contact partners or operate equipment.

## Architecture

Start with one repository, one typed Python application layer, one worker and isolated compute
processes. The CLI, API, scheduler and browser share the same validation, run and result contracts.
Define contracts before consumers and generate the browser client from OpenAPI. All product
components in this section describe the target design. Two architecture documents explain how parts
of the specification fit together: [decision support](decision-support.md) and
[engineering qualification](engineering-qualification.md).

| Boundary | Proposed implementation | Responsibility |
| --- | --- | --- |
| Application | Python 3.12+, uv, Pydantic, FastAPI | Scenario validation, jobs, permissions, workloads, comparison and reporting. Keep scientific logic out of command and HTTP handlers. |
| Catalogue and job store | PostgreSQL, SQLAlchemy and Alembic. Add PostGIS for regional work. | Identities, revisions, membership, schedules, job leases and references to immutable artifacts. |
| Primary orbit runner | Java 21, Maven Wrapper, Orekit 14.0 and JUnit | Time, frames, propagation, site geometry and event detection. |
| Second orbit runner | Separately pinned Brahe Python bindings and Rust implementation | Recompute supported states, frame transforms and access events from the original inputs. |
| Packet runner | Pinned Hypatia commit, satgenpy, ns3-sat-sim and versioned Orekit mobility adapter in an isolated environment | Execute native and Orekit-driven cases. Retain the consumed mobility, link decisions, routes and packet events for each. |
| Analytics | Local files, JSON Schema, Parquet, PyArrow and DuckDB | Versioned manifests, immutable tables, sliced reads, metrics and provenance. |
| Workspace | TypeScript, React, Vite, pnpm, CesiumJS, ECharts and Playwright | Forms, table, 2D map, 3D globe, synchronised timelines, evidence and export. Use a local globe without online imagery when offline. |
| Partner boundary | Versioned data files and an offline conformance runner | Accept approved source, operator, receiver, test bench and consumer traces. No live device privileges for a solver. |

Run batches through versioned file contracts with read-only inputs, a private output directory and
bounded progress events. Only acquisition adapters need network credentials. Use one scheduled
invocation of the due-refresh command and a central lease per provider request. Retain the existing
Make entry points. Additional brokers, a persistent JVM pool and distributed storage require
measured demand.

Default to a local, authenticated workspace. A team deployment must define its access boundary
before remote use. Separate read, submit, acquisition, promotion and export rights. Check current
authority on every operation, including cached slices and derived exports. Unknown rights deny
access. Offline mode disables scheduled and implicit downloads. Partner files are data, never
executable plugins.

### Repository boundaries

The Python application in `src/hsn_kit/` owns validation, policy and job coordination. Keep
versioned exchange schemas in `contracts/`, database revisions in `migrations/`, engine environments
in `runners/` and the generated OpenAPI client in `web/`. The worker alone publishes result
references. The [project rules](../../AGENTS.md#hsn-kit-boundaries) assign tests and dependency
direction. Introduce each component with the task that uses it.

### Candidate libraries

Two of the owner's libraries are evaluated candidates. Neither is a dependency until a spike at the
start of its owning task confirms the fit.

| Library | Candidate use | Open questions for the spike | Owning task |
| --- | --- | --- | --- |
| [kn-ontology](https://github.com/volod/kn-ontology) | C01 and C05 provenance: immutable source snapshots and their change list, qualified membership statements with separate effective, event and recorded times, retained conflicts, typed units and content keys | Map a membership assertion and an element record to its statements. Its canonical JSON differs from RFC 8785, so HSN revision hashes stay RFC 8785 unless the spike shows one rule can serve both. Measure the cost of its rdflib dependency | `catalogue-revisions` |
| [ss-common](https://github.com/volod/ss-common) | One contract source that generates Pydantic models, JSON Schema and Parquet schemas, including closed lists such as cause codes and statuses | Generate `observations.parquet` and the cause-code list from one source. Confirm the package is exported and released. Adoption would change the `contracts/` convention in AGENTS.md | `scenario-contracts` |

### Scenario and run contract

A draft is editable. A revision is immutable. A run is one execution of a resolved revision. A trial
is a set of linked observations from a simulation, replay or physical session. Never reuse a run ID
as a physical trial ID.

1. Resolve a versioned JSON or YAML draft to canonical JSON. Include a closed list of allowed
   fields, schema versions, explicit defaults, typed units and references by content digest. Reject
   duplicate keys, unsafe YAML constructors, non-finite values, unresolved references and invalid
   intervals. Return a field path and reason before scheduling.
2. Bind object membership, source bytes or permitted references, information cutoff, site datum,
   masks, time scales, Earth orientation parameters (EOP), leap seconds, forces, event settings,
   workload, topology, hardware, authority and clock profiles, random seeds and engine pins. Hash
   the canonical inputs. Keep geometry, policy and workload hashes separate so a policy change can
   reuse matching geometry.
3. Submit the revision through the CLI or `POST /v1/runs`. Return HTTP 202 and a run ID on
   acceptance. Repeating an idempotency key with the same inputs returns that run. A different
   payload with the same key returns 409. Invalid input returns 422 or a nonzero CLI exit. Both
   interfaces report the same field errors.
4. Expose state through `GET /v1/runs/{id}`. A queued run can start or be cancelled. A running
   attempt can succeed, fail, be cancelled or lose its lease. Retry a lost lease with a fresh
   attempt ID and the same inputs. Publish a validated manifest only if the attempt still owns the
   lease. A late writer loses the conditional update.
5. Return result slices and a manifest through the same application layer. A successfully executed
   experiment can report a failed hypothesis. Missing required outputs make the execution
   incomplete. Preserve diagnostics and the previous successful result.

Store files under `$DATA_DIR/<method>/<run-id>/`. Validate checksums, row counts and foreign keys
before the single transaction that publishes the manifest reference and final status. Private,
partial and cancelled outputs stay out of published results. A cleanup operation must retain
referenced artifacts. Never silently fetch replacement data during replay.

Use the same versioned normalisation rules for CLI and API. Apply defaults and unit conversions
before [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785) serialisation and SHA-256 hashing. Encode
IDs as strings and exact nanosecond counts as decimal strings. Reordered object keys must give the
same digest. A changed EOP bundle invalidates geometry reuse. Scope submission keys to caller and
operation for the run lifetime. Concurrent identical submissions with the same key create one run.

Write immutable files per attempt. Cancellation and publication compete for one conditional state
change. The first committed terminal state wins. Bound retries in the frozen run policy. After a
crash before commit, ignore unpublished files and retry within budget. After commit, return the
existing result. A missing or corrupt referenced file blocks replay and triggers a verified restore
or an explicit unavailable result. Never repair a run by substituting newer inputs.

### Evidence contracts

| Artifact | Minimum contents and owner |
| --- | --- |
| `run_manifest.json` | Application owns revision, input hashes, engine and adapter versions, build and image identifiers, settings, permissions, status, warnings and output digests. |
| `states.parquet` and `orbit_residuals.parquet` | Orbit runners record object, engine, instant, scale, frame, position, velocity and units. Comparator records paired errors, unmatched events and tolerances. |
| `mobility_events.parquet` | Packet runner records the mobility mode, node and object IDs, simulation tick, consumed position and frame, peer, range, propagation delay and link transitions. Bind to the run manifest, node map and applicable trajectory digest. |
| `contacts.parquet` and `routes.parquet` | Geometry and network adapters record endpoints, direction, link type, validity, constraints, topology source, ordered hops, node map, route version and evidence reference. |
| `observations.parquet` | Workload or replay owner lists every expected observation before joining events, with workload ID, device, sample index, site, generation instant, deadline, eligibility and required product rule. |
| `message_events.parquet` | Experiment owner records trial, device, observation, message, attempt, trace, provider, event, payload and wire bytes, raw time, clock ID, corrected time and uncertainty. |
| `pnt_solutions.parquet` | PNT adapter records solution, epoch, platform, receiver, observables, permission reference, uncertainty, validity and independent truth reference. |
| `products.parquet` | Processing adapter records product ID and version, required observations, validation, publication, consumer receipt and deadline. |
| `evidence.json` | Evaluator records per-claim scope, method, origin, numerator, denominator, units, threshold, uncertainty, status, reason, trace references and reviewer when applicable. |

Key observations by workload, device and sample index across alternatives. Scope events to a trial
and producer event ID. Distinguish execution attempts from message attempts. Link packets and
traversed hops to message attempts, products to observation keys and receipts to consumer, product
ID and version. Preserve separate receipts as events. Identical resubmission of one event has no
effect. Reject conflicting reuse or missing references before scoring. Freeze a receipt log cutoff
for each report. Later receipts require a new evaluation.

Each artifact schema defines keys, required fields, null meanings, units and ordering. The manifest
lists required artifacts by run type. A delivery claim needs the expected ledger and evidence of
receipt or loss, including observation horizon and log gaps. A missing trace cannot prove packet
loss. A known expiry can prove a miss even if no product exists.

Every artifact declares its schema version and producer. Report a missing stage explicitly. A
geometry-only run has no packet or delivery result. Mark analysis as `simulated`, `replayed`,
`bench_measured` or `flight_measured` per claim. Retain the origin of replayed data separately. A
replay of a flight log is a replay with flight provenance. Keep approvals and independent
attestations as separate scoped records.

For comparisons distinguish `pass`, `fail`, `unsupported`, `indeterminate` and `not_run`. Only a
pass meets a required comparison. Include sample count, missing observations, maximum residual,
worst epoch and applicable P50, P95 and P99. State the percentile method. For one-way timing retain
offset, drift, calibration window and endpoint uncertainty. A latency interval crossing a deadline
is indeterminate. A measured round trip can be reported separately.

### Compatibility and recovery

Use major versions for incompatible meanings, units or required fields. Add only optional, defaulted
fields within a compatible revision. A consumer rejects an unknown major version before mutating
data. Describe each conversion, test a prior fixture, write a new revision and retain a readable
original. Verify restoration from a backup before a destructive migration. No existing client
compatibility contract has been supplied. Preserve the HSN Kit commands and Make entry points when
extending the product.

Use synthetic data in tracked tests. Enforce per-source import, retention, display and export
permissions. Restrict files to the run workspace, bound archive expansion and record counts, redact
credentials and use pseudonymous trial identifiers. An export must list withheld artifacts and
whether offline replay remains possible. A recipient lacking restricted inputs may inspect an
authorised summary without receiving a false reproducibility claim.

Record permitted retention periods for raw and derived data. On mandatory expiry remove protected
material, retain only allowed provenance and flag affected replays as unavailable. A run referenced
by a stored derived report keeps its record and non-protected files until every such report is
deleted. Mandatory expiry still removes its protected material and makes each dependent report
unavailable. Reject unknown fields in input drafts. Readers of compatible output versions may ignore
optional additions only if their meaning is unchanged.

### Model boundaries and engineering risks

| Risk | Test and decision rule |
| --- | --- |
| Both orbit engines share an assumption or mishandle long IDs | Compare against published vectors and use six- and nine-digit identity round trips. Block the affected profile on truncation or unresolved discrepancies. |
| Native packet mobility differs from Orekit | Compare positions, link distances and contact boundaries at common times. Keep native results separate when the discrepancy can change connectivity. |
| Aggregate statistics conceal missing passes or data | Match events individually. Report unmatched items, unknown time and bounds, even when mean residuals are small. |
| Data volume exceeds one host | Preflight memory and disk, stream by time and object, and record peak memory, stored bytes and elapsed time. Reject an over-budget run before allocation. |
| Partner evidence is unavailable | Accept a scoped simulation or replay result. Keep the corresponding field claim open with the missing evidence named. |

A full day sampled every 10 s for 10,000 objects yields 86,400,000 states. Six 64-bit coordinates
alone require 4,147,200,000 bytes. At 1,000 sites this would produce 86.4 billion candidate pairs.
Do not materialise that tensor. Check conservative filtering against brute force on small examples.
A sizing estimate is not a benchmark.

## Reference experiments

Use separate fixtures so each expected result has an identifiable cause. All fixture numbers are
proposed regression examples. None is an operator service level, a flight measurement or a
procurement threshold.

### F1 - Hybrid contact and switching

The observation window is `[0,60)` minutes. Use half-open intervals throughout. A has `[0,15)`,
`[25,45)` and `[50,60)`. B has `[10,30)` and `[40,55)`. Both are fully observed and eligible for
this fixture.

| Quantity | Expected result |
| --- | --- |
| A and B separately | 45 min and 35 min |
| A only, both, B only, neither | 25 min, 20 min, 15 min, 0 min |
| Ideal union | 60 min. Adding B to A contributes 15 min. |
| Single radio | Begin on A at zero cost. Stay until loss. Start switches at minutes 15, 30, 45 and 55. Each costs 5 s. Connected time is 3,580 of 3,600 s. |

### F2 - Workload and capacity

This safe workload fragment defines a repeatable demand stream. A complete run also resolves the
selected source, link and processing profiles.

```yaml
schema_version: 1
experiment: environmental-telemetry
start_utc: "2026-12-21T00:00:00Z"
duration_s: 3600
seed: 42
timely_delivery_targets:
  aggregate_min_percent: 99
  per_device_min_percent: 90
devices:
  count: 100
  first_sample_s: 0
  period_s: 300
  phase: aligned
  payload_bytes: 64
  deadline_s: 120
  buffer_messages_per_device: 12
  overflow: drop_oldest
  retry_limit: 0
product:
  mapping: one_per_observation
  receipt: consumer_ack
```

Generate one observation per device at seconds 0 through 3,300 in steps of 300. The 12 aligned
bursts contain 1,200 distinct observations, 76,800 payload bytes, 6,400 bytes per burst and an
average of 170.67 payload bit/s rounded to two decimals. All deadlines fall inside the hour.

For a deterministic capacity test add 16 bytes per message and a single FIFO link at 640 bit/s. Open
it for the first 60 s of each 300 s period. Transmission must fit entirely inside a contact.
Completion at the closing instant is allowed. Use zero propagation and processing time, immediate
receipt, no losses and no retries. Expire waiting messages at their deadline before the next
contact.

For F2 and F5 start empty, order simultaneous arrivals by ascending numeric device ID (1 through N),
and keep the same IDs across populations. Process completions and receipts first, then expiries,
changes in readiness and new arrivals before dispatch. Start only on a ready link if the complete
transmission fits. Keep unserved items until expiry. The synthetic receipt consumes no return
capacity.

Each 640-bit message occupies 1 s. The link admits 60 per burst. For 100 devices, 720 arrive by
deadline and 480 expire. Of 60, 61 and 100 devices tested, 60 is the largest population meeting both
targets. Each of the 60 delivers 12 of 12. At 61 the result is 720 of
732, or 98.36%, with device 61 delivering zero of 12. Doubling the rate to 1,280 bit/s delivers all
1,200 at 100 devices. This verifies that tested point only.

### F3 - Independent consumer replay

Reuse the F2 observation IDs with a separate receipt log, independent of the capacity test. The
earliest valid receipts cover 1,140 IDs at 10 s and 30 more at 125 s. Thirty have no receipt after a
complete observation period. Add 12 duplicate receipts for timely IDs at 11 s. Expected results are
95% timely, 97.5% eventually received, 30 late, 30 missing and 12 duplicates.

Assign those three groups in sample index then device order. Times are delays from generation.
Observe continuously through the hour. The first 12 timely IDs each have a second distinct receipt
event. Reimporting the file leaves the counts unchanged. If the log instead stops at second 3,360
inclusive, the last 60 IDs are censored. Timely delivery is bounded by 95% and 100%.

### F4 - Integrated orbital path

Use a small TLE-compatible synthetic LEO dataset with a frozen epoch, two sites, an orbital gateway
G, relays R1 and R2, and an application endpoint. Configure a forward path from the source site to
G, G to R1, R1 to R2 and R2 to the exit site. Attach the application sink to that site. Disable
shortcuts. Before scoring, freeze the common TLE epoch, exact elements, file order and node map,
station coordinates, link limits, update interval, queue sizes, time origin and injection instant.
Bind one F2 payload to that instant with a 120 s relative deadline. Verify the path remains usable
through traversal in each relevant model. Record contact times, rates, processing costs and
forwarding state. The synthetic sink emits the consumer receipt only after successful validation. A
fixture in which the required path never exists fails setup.

Run Orekit and Brahe on the same orbital input and compare the common epochs and events. Run the
corresponding native Hypatia network, correlate the packet at both endpoints and produce one
consumer event by deadline. Repeat with the same offered packet and no retries in a separate native
topology omitting R1 to R2 from the outset. Regenerate dependent forwarding state. Require evidence
of injection, no alternate route, a traced drop or no-route decision and no receipt through the
deadline. A setup failure, absent trace or mismatch changing path feasibility cannot pass this
control. Keep the observed geometry differences in the report. F1-F3 totals are independent of this
short network experiment.

**Required Orekit-driven check.** Run the intact single-packet case again in Hypatia with
`orekit_replay`. Require both ISLs and one valid receipt by deadline. Compare the simulator's
consumed states, link ranges, delays and contact boundaries with independent evaluations from Orekit
at the same instants. Include samples between input epochs. Report native differences separately.

For the control, preselect a second valid synthetic orbit for G that moves the source-to-G contact
opening from before injection to after it. Freeze both predicted event times before execution. Keep
the injection instant outside the timing tolerance of both openings. Change only G's trajectory and
regenerate dependent link and routing data. Keep sites, topology, policy, packet, seed and injection
fixed. With no buffering, retries or alternate path, require a changed position at injection, the
predicted later opening, a traced no-link or no-route decision and no receipt by deadline. Observe
through both the opening and the deadline. A forwarding change alone fails.

**Required loaded cross-check.** In a separate native run on the intact path, offer two tagged F2
observations from devices 1 and 2 in that order at the same instant to the initially idle first
link. Give each a 120 s deadline. Use a FIFO with space for both, no competing traffic, retries or
inter-packet gap. Freeze the wire size B in bits per packet including headers, the rate R in bit/s
and the simulator tick. Verify these against the native inputs and trace.

Before inspecting the trace, use the C10 sizing model with those inputs to predict first-link queue
waits of zero and B/R seconds. Choose B/R greater than two ticks so zero wait for both can be
rejected. Join the C09 native enqueue and transmission start times to the predictions by packet and
observation ID. Retain both waits, start-time separation and residuals. Require device order, each
wait and the B/R separation within one tick, both packets traversing both ISLs, no loss and two
distinct valid consumer receipts by deadline. Missing evidence or a mismatch blocks acceptance. As a
negative control, shifting only the second start by two ticks from its exact prediction must fail
the comparison.

### F5 - The hybrid infrastructure decision

Apply F1 as an assumed service schedule to the F2 workload. Replace the periodic 60 s link windows
with the selected service windows. Use one 640 bit/s FIFO server, the same 80 wire bytes per message
and the same 120 s deadline. Connectivity is immediate in each single-provider run. In the hybrid
run use the F1 policy and F2 event order. Expire unserved messages at their deadline. Completion
exactly at 120 s counts.

| Service policy | Timely observations | Explanation |
| --- | --- | --- |
| A alone | 900 of 1,200 | Nine of the twelve burst epochs have service. |
| B alone | 700 of 1,200 | Seven bursts have service. |
| A and B, single radio, 5 s switches | 1,200 of 1,200 | The last message in each affected burst arrives at 105 s. |
| A and B, single radio, 30 s switches | 1,160 of 1,200 | Four bursts deliver 90 each. Eight unaffected bursts deliver 100 each. |

Of these four cases only the 5 s hybrid passes both targets, with 12 of 12 timely for every device.
The ideal geometric union remains 60 min in both hybrid runs. The reviewer must be able to locate
the 40 expiries and attribute them to the interaction of burst size, rate, deadline and switch
delay. These assumed service windows carry no operator claim.

Check the boundary separately under the fixed F2 ordering. At a 20 s switch the last device finishes
exactly at 120 s and all 1,200 observations pass. At 21 s, 1,196 are timely, but device 100 misses
all four affected bursts. Its 8 of 12 fails the 90% minimum. At 23 s the aggregate still passes at
exactly 1,188 of 1,200 (99%), but devices 98-100 each deliver only 8 of 12, so the combined verdict
is fail. At 24 s, 1,184 of 1,200 also fails the aggregate test.

### F6 - Computed contacts drive the decision

F5 uses assumed service windows. F6 replaces them with contacts computed from frozen orbits, so the
orbit engines change a reported verdict. Every value below follows in closed form from the stated
geometry and is frozen before any engine runs.

**Geometry.** Both constellations use circular Keplerian orbits with zero inclination in CIRS, the
frame whose pole is the Celestial Intermediate Pole, at the F2 epoch `2026-12-21T00:00:00Z`. Use
mu = 3.986004418e14 m^3/s^2. The site is at WGS84 latitude 0, longitude 0 and height 0 m, which
gives a radius of 6,378,137 m and a radial normal. Use zero EOP corrections (UT1-UTC, polar motion
and celestial pole offsets), an Earth rotation angle rate of 7.292115146706979e-5 rad/s, a 10 deg
mask and no refraction, light time or aberration. Satellite k of a constellation with N satellites
starts at phi + 360 k / N degrees east of the site meridian, measured in the direction of motion. An
engine that cannot represent this frame reports `unsupported` for F6 contacts. Engines may propagate
in another quasi-inertial frame after rotating the frozen CIRS states into it.

| Constellation | Satellites | Altitude | phi | Pass | Revisit | Contact windows in `[0,3600)` s |
| --- | --- | --- | --- | --- | --- | --- |
| A6 | 6 | 1,050 km | 8.5 deg | 850.976 s | 1,146.681 s | `[0,263.0)`, `[558.7,1409.7)`, `[1705.4,2556.4)`, `[2852.1,3600)` |
| B6 | 6 | 1,150 km | 25.0 deg | 915.960 s | 1,171.810 s | `[225.6,1141.5)`, `[1397.4,2313.3)`, `[2569.2,3485.2)` |

Window boundaries are rounded to 0.1 s. The manifest keeps full precision, and the 30 s margin makes
the rounding irrelevant to every computed-window count. Assumed windows have no such margin and use
the three-decimal values below, never the 0.1 s rounding. The first A6 window belongs to satellite
0, which rose about 587.9 s before the epoch. The window is clipped at the start of the observation
window. Passes of one constellation never overlap, so no satellite handover occurs within a
provider. A provider serves a burst when one of its windows covers the interval from 30 s before
generation, or from the start of the observation window if later, to 30 s after the deadline. Setup
fails if any pass rise or set lies within 30 s of a burst's generation-to-deadline interval.
Clipping at 0 s and 3,600 s is exempt. The closest rise or set is 32.1 s away. A6 serves the bursts
at minutes 0, 10, 15, 20, 30, 35, 40, 50 and 55. B6 serves the bursts at minutes 5, 10, 15, 25, 30,
35, 45, 50 and 55. So minutes 0, 20 and 40 are A6 only, minutes 5, 25 and 45 are B6 only and the
other six are served by both.

**Policy and link.** Use the F2 workload, the F5 link and deadline and F2 event order. Begin on A6
at zero cost when it is available at minute 0, otherwise on the first available provider. Stay on
the current provider until loss. On loss, switch to the other provider if it is available, otherwise
acquire the first provider that becomes available. Each switch or acquisition costs 5 s.

| Check | Expected result |
| --- | --- |
| Orekit and Brahe contacts | Each engine's windows match the table one-to-one within the C08 rise and set tolerance. |
| Sizing from computed contacts | A6 alone and B6 alone each deliver 900 of 1,200, with every device at 9 of 12, so both fail. The hybrid delivers 1,200 with every device at 12 of 12 and passes both targets. The Orekit and Brahe windows give identical verdicts. |
| Negative control | Removing A6 satellite 0 leaves only the minute-0 burst unserved. The hybrid delivers 1,100 and every device delivers 11 of 12. The device minimum passes, the aggregate fails at 91.67% and the combined verdict fails. All 100 misses carry `no_service`. |
| Assumed versus computed | Planner-style assumed windows repeat each mean pass at its mean revisit interval from minute 0: A6 `[0,850.976)` every 1,146.681 s and B6 `[0,915.960)` every 1,171.810 s. With the same policy and link, the hybrid on assumed windows delivers 915 of 1,200: the minute-15 burst delivers devices 1-15 before B6 ends at 915.960 s, and the bursts at minutes 35 and 55 deliver none. Devices 1-15 reach 10 of 12 and devices 16-100 reach 9 of 12, so the hybrid fails, while the computed hybrid passes. |

The 30 s margin keeps any in-tolerance engine difference from changing a count, so an engine verdict
difference in F6 fails the fixture. These contacts are geometric visibility under a two-body model
and carry no operator, RF or perturbation claim. F6 shows that computed and assumed windows can give
different verdicts. It is a capability demonstration and does not count as evidence for stop rule S2
in the [product decision gate](#product-decision-gate).

### Reference run

One offline command, `hsn-kit reference`, runs the requested F1-F6 fixtures from their frozen
manifests. Reference profiles freeze those manifests. Release verification delivers the command,
because it needs every evaluator. For each fixture it prints expected and observed values, the
verdict and the evidence path. A fixture whose pinned engine is absent reports `not_run`, never
`pass`. The overall result is `pass` only when every requested fixture passes. Otherwise it takes
the worst fixture status in the order `fail`, `indeterminate`, `not_run`. The command exits zero
only for `pass`. Ordinary CI runs the engine-free fixtures, including F6 sizing from its frozen
closed-form windows. Engine fixtures run in the heavy or adapter checks.

## Candidate capabilities

The [registry](#capability-registry) maps the approved first release to work. C01-C15 retain their
design references for traceability. C07 remains a later extension. The scenario, evidence,
permission and recovery rules apply to every capability. Each named reviewer evaluates both
examples.

### C01 - Catalogue and revisions

`catalogue-revisions` lets an analyst resolve a named fleet or synthetic shell to an auditable set
of physical objects at a cutoff. The catalogue supports search by system, operator, orbit class and
group. It owns immutable payloads, acquisition attempts, aliases, dated membership assertions and
revision history. Record the element epoch, publication time if known, acquisition time and validity
separately. Use only information available at the stated cutoff in an as-known study. Label
retrospective substitutions explicitly.

For as-known replay require evidence of availability by cutoff for both elements and membership. Use
acquisition time if publication is unknown. A pre-cutoff epoch alone is insufficient. An unresolved
tie between conflicting records blocks automatic promotion.

Keep stable internal object IDs, lossless decimal NORAD IDs up to nine digits and a reversible
adapter map. Decode Alpha-5 only at the legacy boundary. A shared object counts once in a physical
union. Keep unknown membership, exclusions and age distributions visible. Import does not establish
commercial availability.

- **Pass.** The data reviewer imports the same fixture twice. One payload and two acquisitions
  remain. IDs `100001`, `100002` and `123456789` round-trip unchanged. A duplicate group membership
  adds no physical object. A new revision leaves an old run readable.
- **Fail.** An import contains a conflicting alias or a record available only after the historical
  cutoff. Quarantine conflicts, exclude unavailable records from that replay, identify affected rows
  and preserve the last accepted snapshot.

### C02 - Primary orbital calculations

`orbital-geometry` lets a flight dynamics engineer propagate a frozen fleet and find visibility from
WGS84 geodetic sites. Orekit 14 owns the primary result. Use the declared GP mean-element theory and
appropriate near-Earth or deep-space branch. Preserve native TEME output for SGP4. Never pass GP
mean elements to an osculating model or force long IDs through legacy TLE text.

For synthetic cases support explicit planes and circular Walker delta shells. Define positive
integer total satellites T and plane count P, integer phase F, inclination, radius or altitude
convention, epoch and reference angles. Require T divisible by P and `0 <= F < P`. For zero-based
plane p and slot q, add `360 p / P` degrees to the first ascending node and
`360 q / (T / P) + 360 p F / T` degrees to the reference argument of latitude, modulo 360. Record
the phase convention. Keep two-body and perturbed models distinct. Do not assume an operational
attitude, beam or active payload.

Store SI states in named frames and times in named scales. Use UTC at interfaces and elapsed SI
seconds internally. Record the time scale and Earth-fixed frame realisation used for each
transformation. Require ellipsoidal site heights or a named geoid conversion. Freeze EOP and
leap-second data. Record mask, refraction, root tolerance and maximum event-check interval. Clip
open passes at both boundaries. Repeat with a finer search interval to test missed short passes.

- **Pass.** The orbit reviewer runs one near-Earth and one deep-space
  [Vallado reference case](README.md#orbit-reference-vectors) at their published
  valid epochs. Verify one medium Earth orbit (MEO) and one geostationary (GEO) example when
  claiming those profiles. Proposed maximum native errors are 10 m and 0.01 m/s. A non-grazing
  midnight pass stays one interval under refinement.
- **Fail.** A wrong frame, unsupported theory, absent required EOP or an invalid Walker count
  produces a precise diagnostic. Never invent Earth-fixed coordinates. Preserve any independently
  valid native-stage results.

### C03 - Point comparisons

`point-coverage` lets an analyst select sites, a window and a mask, then compare one or many
systems. The interval engine merges overlapping or touching windows per system before computing
union, intersection, incremental opportunity, simultaneous distinct spacecraft and common outage.
Keep the requested duration as denominator. Where unknown data can change a result, report lower and
upper bounds and unknown duration.

The default output is geometric visibility. A transparent service path additionally requires
simultaneous terminal and gateway access to the same spacecraft. A routed path requires a declared
topology with valid links at traversal time. Missing eligibility, beam, RF or rate information makes
the affected service claim unknown. Allow a separate named assumption profile.

- **Pass.** The coverage reviewer reproduces every F1 set duration. Masking B from minute 15 to 20
  as unknown changes the union bounds to 55-60 min over the same 60 min.
- **Fail.** Adding 45 and 35 produces an impossible 80 min. Seeing different satellites from a site
  and a gateway without a connecting path must never produce confirmed service.

### C04 - Terminal switching

`terminal-switching` lets a terminal engineer apply an eligibility and radio policy to the same
opportunities. The policy owns preference, tie-breaking, acquisition, failed acquisition, return
rules and radio count. Keep current service until loss for F1. An alternative must stay eligible
through acquisition and be usable at completion. Abort and re-evaluate if it disappears. Dual-radio
handoff needs an independently ready second radio.

Record requested, ready and first-use times, overlapping readiness, disconnected duration and cause.
Count satellite handovers within a provider separately from provider switches.

- **Pass.** The terminal reviewer obtains four switches and 3,580 connected seconds on F1. Setting
  the delay to zero yields 3,600 s without recalculating geometry.
- **Fail.** An alternative visible for only 3 s during a 5 s acquisition contributes no connected
  time. Counting both radios as bonded capacity without a capacity model fails review.

### C05 - Interactive input and refresh

`scenario-inputs` gives the analyst a form, file preview and scheduled acquisition through one
staging service. Support editing site, time, mask, shell, membership overrides, workload and
policies. Accept versioned JSON or YAML scenarios, GP CSV or JSON, supported OMM XML or KVN, legacy
TLE and site CSV. Reject an unsupported theory or ambiguous unit with file and field details.
GeoJSON region evaluation belongs to C07.

- Treat a curated catalogue as a dated reference with source URLs. An authorised export may supply
  metadata. Depend on no undocumented API, page scraping or redistribution right.
- Configure one authorised GP feed for the first release. Pin the adapter, format definitions,
  endpoint, policy version and review date in a source profile. Request a selected group as
  compressed CSV when available. Apply the stricter of the profile cadence and a two-hour minimum
  across clients and restarts. Download once per needed update. Disable automatic redirects. On any
  non-200 response including 301 suspend provider polling until recorded human review. Record any
  provider-defined defaults restored during parsing. Block acquisition if rights or policy are
  unknown.
- A replacement source needs its own reviewed profile. Do not reset an existing provider's
  suspension or request history by renaming it or changing endpoints. Defer historical archives and
  operator ephemerides to later authorised adapters. Store credentials outside run artifacts.

Show new, changed, missing, stale, rejected and conflicting records. Promote a validated snapshot
manually or under a saved clean-import policy. Require an explicit rebase of existing drafts.
Interrupted imports leave no partial promotion.

- **Pass.** The ingestion reviewer stages equivalent manual and file edits, then uses a fake clock
  and recorded responses. Two clients requesting the same due group cause one fetch. A clean refresh
  produces a diff and a new revision. Replaying the previous run offline preserves its results.
- **Fail.** An empty group, malformed record or HTTP 403 cannot replace valid data. Record a visible
  failure, suspend automatic acquisition and prevent a browser refresh from bypassing the
  suspension.

### C06 - Visualisation and export

`comparison-workspace` lets an analyst move between a catalogue, revision diff, map, globe,
timeline, comparison table and evidence report. The workspace reads result slices using one clock
and selection. For two systems show A only, B only, both, neither and unknown using text or symbols
as well as colour. For larger sets expose membership and marginal contribution relative to an
explicit baseline.

Display contact, eligible service, packet path and observed delivery as distinct layers. Selecting a
gap or observation reveals inputs, limiting stage, assumptions and evidence. The evidence view also
shows the C10 run difference, with changed hashes, changed counts and the cause of each changed
observation, and the tipping-point brackets. Both follow the same selection, stale-response and
export rules. Export permitted manifest, summary JSON, tabular CSV and scientific Parquet.
Decimation and interpolation affect drawing only.

For the spatial check use the intact F4 orbital results. Start with a fresh browser profile and
external network access blocked. Select R1 on the 2D map at a recorded epoch, switch to the globe,
rotate and zoom, then scrub to a second recorded epoch. Select R2 on the globe and return to the
map. At each step verify the run, object and instant against the timeline, table and source state in
the evidence view. A missing globe, reliance on remote assets or a stale selection fails C06.

- **Pass.** The UX reviewer plays F1 offline at two speeds and zoom levels. An export still gives
  3,580 s under the single-radio policy. A selected transition opens the corresponding event. A
  restricted export states which input is withheld.
- **Fail.** A missing interval appears as a known outage, a stale layer survives a run change or the
  browser derives scientific metrics from displayed samples. Discard stale responses and retain the
  last identified complete view.

### C07 - Regional estimates and scale

`regional-coverage` extends point comparisons to a supplied GeoJSON region after the initial
release. The spatial evaluator owns topology validation, holes, dateline handling, clipped area
weights, sampling and refinement. Report the area-time mean, worst sampled site, fraction of time
all sampled sites meet the threshold, unknown area and sensitivity to spatial and time steps
separately.

- **Pass.** The spatial reviewer uses two cells weighted 1 and 3 with respective availabilities 100%
  and 0%. The mean is 25%, the worst is 0% and simultaneous full coverage is 0%. A split dateline
  fixture preserves area within a declared tolerance. Repeat with finer cells and time steps.
- **Fail.** A self-intersecting polygon, excessive resource estimate or non-convergent refinement
  requires an explanation. Do not silently repair the geometry or advertise continuous coverage from
  a sample.

### C08 - Independent orbit comparison

`orbit-comparison` gives a science reviewer an independent Brahe computation. Supply the same
original supported elements, model constants, epochs, site data, EOP and masks. Compute states and
passes independently. Compare native TEME before Earth-fixed coordinates, then elevation, range and
rise/set times. Use circular azimuth errors and mark azimuth undefined at zenith. Match events
one-to-one by object, site and overlap. Preserve unmatched events and common model assumptions.

Freeze non-empty case lists, expected pass counts, reference epochs and refinement steps before
evaluating C02 and C08. Compare Euclidean state residuals in a common frame. Require at least one
complete rise/set pair for C08. A split, merged or ambiguously paired event fails the fixture. A
finer search must preserve the event count and boundaries within the declared tolerance. Report
range and Earth-fixed differences separately from the native gates.

- **Pass.** On a frozen, non-grazing compatible LEO example, the reviewer requires zero unmatched
  passes, maximum native state differences of 10 m and 0.01 m/s, maximum elevation difference of
  0.01 deg and rise/set differences at most 0.5 s. These are proposed fixture gates. Freeze them
  before evaluation and retain residuals by epoch.
- **Fail.** Inject a 2 s shift in one paired event. The comparison fails even if the mean is small.
  An unavailable model is `unsupported`. Shared assumptions limit what agreement proves about a real
  orbit.

### C09 - Packet simulation

`packet-simulation` lets a network engineer test timing, routes, contention and loss on a bounded
LEO case. Use [Hypatia](https://github.com/snkas/hypatia) with a pinned ns-3 environment. Generate
[satgenpy inputs](https://github.com/snkas/hypatia/blob/master/satgenpy/README.md) with a reversible
node map, TLE-compatible satellite data, ground sites, interfaces, ISL topology, bandwidth and
forwarding state. Capture the configuration actually consumed, packet IDs, queue events, route
versions, link rates, time origin and seed.

The upstream simulator calculates satellite mobility. Label its baseline `native_geometry`. Compare
sampled positions, distances and link validity with Orekit and report differences. Compare unloaded
packet timing against the sum of per-hop propagation, serialisation and declared processing delays
using the actual wire sizes. Isolate queueing, retransmission and routing effects in loaded runs.
Reject an incompatible native input without changing its orbit.

In `orekit_replay`, use the frozen C02 states for satellite positions, propagation delays and link
eligibility throughout the packet run. Bind the mode, adapter build, state digest, node map, time
origin, tick duration, frame, units, sampling interval and interpolation rule to the manifest and
cache key. Reject incomplete time coverage, duplicate epochs per object or inconsistent mappings
before execution. Never extrapolate or silently fall back to native propagation.

For the adapter runs, freeze numeric position, range, delay and event-time tolerances before running
F4. Compare at input epochs, independent intermediate epochs and link transitions. Require every
expected transition to match once, with no extra transitions and all residuals within tolerance.
Preserve simulator-side observations separately from adapter inputs. A missing trace or unsupported
adapter leaves the release gate open.

- **Pass.** The network reviewer runs both F4 modes in Hypatia and verifies the Orekit-driven
  control. In the native baseline the named message traverses both ISLs and reaches the consumer.
  The cut-edge run fails as specified. The loaded run supplies the matched two-packet trace and
  passes the F4 comparison. For a separate empty-queue, fixed-link, store-and-forward test, a
  1,000-bit wire packet over 1,000,000 bit/s with 2 ms propagation takes 3 ms within one simulator
  tick.
- **Fail.** Missing packet provenance, hidden mobility recomputation or a substitute graph solver
  presented as a Hypatia run fails the gate. Preserve useful independent orbital results and
  identify the failed stage.

### C10 - Satellite IoT infrastructure sizing

The [decision support architecture](decision-support.md) shows how the C10 tools share the evaluator
and ledger. The `decision-evaluations` capability owns the tipping-point search, run difference,
cost comparison, stored reports, entry points and report lifecycle described below.
`iot-dimensioning` owns the evaluator and F2, F5 and F6 sizing.

`iot-dimensioning` lets a planner vary device count, placement, reporting period, burst phase,
payload, expiry, buffer policy, sleep schedule, retransmission limit, link profile and gateway
resources. Use the same generated observations and seeds across alternatives. Model a device queue
separately from network queues and persistent application storage. Document the handling of
simultaneous events, acknowledgements, duplicate attempts and overflow.

Report useful and wire traffic by direction, peak burst, per-link contact capacity, queue occupancy
and oldest age, storage across outages, gateway utilisation, loss causes, latency distribution and
delivery by deadline. At each queue reconcile opening backlog plus arrivals with forwarded, dropped,
expired and remaining items in the same units. Keep retries separate from original observations.
Report energy per unique delivery and cost per useful product only for complete profiles with
defined units and nonzero denominators.

Require an explicit device minimum for sizing, expressed as a percentage above zero and at most 100.
Apply the C14 bounds separately to the full ledger and to each device over the same window. Report
counts, bounds and verdicts for both levels. Identify the worst observed fraction, all failing
devices and all indeterminate devices. A device with no eligible observations remains indeterminate.
Fail if any required verdict fails, pass only if all pass, otherwise report `indeterminate`. When
contact sets from two engines agree within the C08 tolerance but give a different aggregate, device
or combined verdict, report the combined verdict as `indeterminate` with reason `model_sensitivity`
and list the affected verdict levels and devices.

For each target pair list every tested population and combined result, the largest passing test, the
next higher tested failure if known and the bottleneck. State when none pass or no upper failure was
tested. Keep indeterminate results visible. Do not assume monotonic performance or extrapolate a
tested limit into a guaranteed capacity. When no link profile exists, allow a workload report and
withhold a service capacity estimate.

- **Pass.** The infrastructure reviewer reproduces F2, including the 60 versus 61 boundary, the
  effect of doubling capacity and the workload totals. The same evaluator reproduces F5 and
  identifies the four affected bursts. Its FIFO predictions pass the loaded F4 cross-check against
  C09 and reject the two-tick shift. In a separate retry-enabled variant a second attempt changes
  attempt and traffic counters without creating a new observation.
- **Device control.** In a separate scoring example use a 90% minimum and 100 devices with 12
  observations each. With all other devices perfect, 11 timely and one missed on the last device
  passes. Ten timely and two missed fails despite 1,198 of 1,200 timely overall. Ten timely, one
  missed and one censored leaves the combined result indeterminate.
- **Fail.** Counting only devices that transmitted, sizing by average bit rate alone or discarding a
  lost queue item violates the contract. Flag the inconsistent result and retain its event trace.

**Tipping-point search.** For one named parameter, a declared list of tested values and otherwise
frozen inputs, evaluate the combined verdict at every tested value. Use the same generator and seed
throughout. A key present at two tested values identifies the same observation at both, and a
population change only adds or removes the keys of the affected devices. Report each tested value
and verdict, every adjacent pair where the aggregate, combined or any device verdict changes, with
the affected devices, the first failing devices and the binding resource on the failing side. Report
every change point when there are several. Never interpolate between tested values or assume
monotonic behaviour. An indeterminate point stays visible and splits a bracket. Before scheduling,
reject an empty list, duplicate values or values of the wrong type, and order numeric values. A
tested value whose run fails or is incomplete reports `not_run` and splits a bracket like an
indeterminate point. Preflight the summed resource estimate of every tested value before starting
any of them, and reject an over-budget sweep before allocation. A search over a declared range that
finds no aggregate, combined or device change, and has no `not_run` or indeterminate point, reports
`no_transition` with the range and step. That is a valid result, not a failure to find a tipping
point.

Each tested value resolves to its own revision and run under the
[run contract](#scenario-and-run-contract). A sweep record holds the parameter, tested values,
declared range, step and child run IDs. The worker publishes the sweep report only after every child
run is terminal. A failed or cancelled child is `not_run`. Cancelling the sweep cancels its queued
children, and running children follow the run contract. Repeating a sweep idempotency key with the
same request returns the same sweep, and a different request with the same key returns 409. The
report of a cancelled sweep records the sweep as cancelled.

- **Pass.** On F5 with switch delays from 0 to 30 s in 1 s steps, the search reports the combined
  change between 20 s and 21 s and the aggregate change between 23 s and 24 s. Device 100 fails
  first, and the binding resource is link time after switch readiness in the four switch bursts.
  Device verdicts also change at every step from 20|21 to 29|30, adding devices 100 down to 91. On
  F2 with 55 to 65 devices it reports the change between 60 and 61 with device 61 failing, and the
  binding resource is the contact capacity of 60 messages per burst.
- **Non-monotonic control.** A stubbed evaluator returning pass, fail, pass and fail for four tested
  values yields three change points. Making the third value's run fail yields `not_run` there and
  splits the brackets around it.
- **Fail.** Reporting one boundary when the tested values contain two changes, or an interpolated
  value such as 20.5 s, violates the contract.

**Run difference and miss causes.** Compare two runs that share observation keys. List changed input
hashes by group (geometry, policy, workload, link and hardware), changed counts per stage and every
observation whose outcome changed. Give each miss one primary cause from a closed list:
`no_service`, `switch_delay`, `queued_behind`, `buffer_overflow`, `link_loss`, `processing` or
`missing_evidence`. Attach the stage and event references. The primary cause is the first matching
rule in this order:

1. `missing_evidence` when a required trace is absent.
2. `no_service` when no usable service interval of the chosen policy is long enough to complete the
   item's transmission by its deadline.
3. `buffer_overflow` or `link_loss` when the item was dropped at that stage.
4. `switch_delay` when a switch or acquisition interval overlaps the item's wait and a deterministic
   rerun of the same queue, with the link ready at the switch request, completes the item by its
   deadline.
5. `queued_behind` when service was available but earlier items used it. A switch that overlapped
   the wait without passing the rerun test in rule 4 is listed as contributing.
6. `processing` when transmission finished but processing or receipt was late.

List every other matching rule as a contributing cause. Do not compare runs with different
observation keys. Report the key difference instead.

- **Pass.** Comparing the F5 hybrid runs at 5 s and 30 s lists one changed policy hash and 40
  changed observations: devices 91-100 in the four switch bursts, each with primary cause
  `switch_delay` and contributing cause `queued_behind`. Comparing A alone with the 5 s hybrid lists
  300 changed observations in three bursts, with primary cause `no_service` in the A-alone run.
- **Capacity control.** In an F5 variant with 121 devices and a 30 s switch, device 121 misses in
  every burst. In the four switch bursts its primary cause is `queued_behind`, with `switch_delay`
  contributing, because it misses even with the link ready at the switch request. Devices 91-120 in
  those bursts keep `switch_delay`.
- **Partial-contact control.** A single item whose only usable service before its deadline lasts 0.5
  s, against a 1 s transmission and with nothing queued ahead, has primary cause `no_service`.
- **Fail.** A miss without a cause, a cause outside the closed list or a comparison across different
  observation keys fails.

**Cost comparison.** An optional cost profile per option declares the incremental equipment and
operating cost over a comparison period, the cost unit and the baseline option. An explicit zero is
a valid cost. With T definitely and U possibly timely observations per option under the C14 rule,
the gain bounds are `T_option - (T_base + U_base)` and `(T_option + U_option) - T_base`. Report both
gain bounds and the cost per additional timely observation at each bound. The bounds coincide when
no observation is possibly timely. Withhold the figure and name the first applicable reason:
`missing_cost` when any cost, the unit or the baseline is missing, `ledger_mismatch` unless both
options score identical eligible observation keys, deadlines and scoring rules, `period_mismatch`
when the period differs from the workload window, and `no_gain` when the lower gain bound is zero or
negative. Report figures, never a recommendation.

- **Pass.** Use A alone as baseline and a synthetic incremental cost of 600 cost units for the
  one-hour F5 period on each other option. The 5 s hybrid adds 300 timely observations at 2.00 units
  each. The 30 s hybrid adds 260 at 2.31 units each, rounded to two decimals. B alone reports
  `withheld` with reason `no_gain`. If 20 of the 5 s hybrid's timely observations were only possibly
  timely (T 1,180, U 20), the gain bounds would be 280 and 300 at 2.14 and 2.00 units.
- **Fail.** Removing the operating cost of the 5 s hybrid yields `withheld` with reason
  `missing_cost`, never a lower figure. A declared operating cost of zero is used as zero. Comparing
  60 devices with 100 devices withholds with `ledger_mismatch`, and so do identical keys with a
  changed deadline.

**Stored reports.** The worker computes each run difference, sweep report and cost report once as a
derived evaluation under `$DATA_DIR/<method>/<id>/`. It has its own input digest and a manifest that
names the source run manifests and the evaluator version. A repeated request with the same digest
returns the stored result. A cost profile is an immutable versioned input with its own digest and
its own import, display and export permissions, and it is part of the cost report's input digest. A
sweep report's input digest covers each child's revision digest and terminal outcome, the parent's
cancellation and the child manifests that exist, so an all-cancelled sweep still has a reproducible
identity. Reads, cached reads and exports check current authority on every input: each source run
and the cost profile. An input that is no longer permitted makes the report unavailable. Derived
evaluations preflight their estimated replay count and storage against the host budget and reject an
over-budget request before allocation. Cause rule 4 runs one replay per switch event and reuses it
for every overlapping miss.

**Entry points.** Submit a sweep through `hsn-kit sweep` or `POST /v1/sweeps` and read it through
`GET /v1/sweeps/{id}`. Request a run difference or a cost report through `hsn-kit compare`, with
`--cost <profile>` for cost, or `POST /v1/evaluations` with kind `run_difference` or `cost`, and
read it through `GET /v1/evaluations/{id}`. Cancel a sweep through `hsn-kit sweep cancel` or
`POST /v1/sweeps/{id}/cancel`. Delete a stored report, including a sweep report, through
`hsn-kit compare delete` or `DELETE /v1/evaluations/{id}`. These interfaces return 202, 409 and 422,
honour idempotency keys, treat repeated cancel and delete requests as no-ops, check the caller's
authority and report field errors exactly as run submission does.

**Report lifecycle.** Derived evaluations follow the run lifecycle: they are queued, run as leased
attempts with immutable per-attempt files, publish conditionally and retry within a bounded budget.
Sweep aggregation is enqueued idempotently, keyed by the sweep and the digest of its child set,
whenever a child run commits a terminal state and again by a worker startup scan for sweeps whose
children are all terminal and whose report is still awaited. A derived report is awaited, published,
failed after its retry budget or deleted. Failed and deleted reports are never requeued
automatically.

**Measurement priority.** In the F5 comparison, report the change from 20 s to 21 s alongside the
aggregate and device verdicts. The aggregate still passes at 21 s while device 100 falls from 12/12
to 8/12. This makes service interruption during a burst a priority for later measurement. Specify
the interval from loss of usable service to resumed service, the offered load, switch direction and
timing uncertainty needed to compare it with the model. Radio readiness alone cannot establish this
interval. The example sets no hardware limit.

### C11 - Hybrid LEO network

`orbital-relay-evidence` supports programme P1. The test engineer joins source, orbital gateway,
relay, downlink, hub and consumer logs by trial, direction, flow and time interval. Record
controller decisions separately from traversed hops. Measure application latency with clock bounds,
unique payload goodput over elapsed time, losses, route switches, outages and recovery. Retain the
offered load and separate propagation delay, measured round trip and measured one-way delay.

A recovery policy specifies a fault time and a stable service interval in advance. Measure from the
fault to the first successful delivery starting that interval. A trial ending before confirmation is
censored. Assign disruption evidence its own origin, even if the route was demonstrated in flight.

- **Pass.** The P1 reviewer reconstructs F4 and labels the result simulated. In a separate 1 Hz
  replay, a fault at second 10 followed by losses through second 12 and successful receipts at 13,
  14 and 15 gives 3 s to recovery under a three-consecutive-receipt rule. End the replay at second
  14 for the negative control. Report censored recovery because only two receipts are confirmed.
- **Fail.** Two single-ISL sessions, a ground hop between relays, an RTT or a generic operator
  statement cannot establish the flight route. Keep the flight claim `indeterminate` with reason
  `route_unverified` even if endpoint delivery succeeded.

**Physical acceptance.** Demonstrate an actual delivered flow in orbit over at least two distinct
consecutive ISLs in the same direction, with no ground hop between them. Correlate endpoint records
with time-matched payload or operator telemetry, or a session-specific attestation establishing the
traversed hops. Pseudonymous hop IDs are acceptable if independently verifiable. The programme
report must include measured performance, switching and recovery under agreed trial conditions and
state which tests took place on a bench or in orbit.

### C12 - Multi-constellation access

`provider-interoperability` supports programme P2. A terminal engineer describes the terminal, hub,
radio chains, modems, antennas, adapter versions, firmware, bands, region and service. Store
operator approval scope and test evidence separately. A changed hardware or firmware combination
requires a new applicability decision. Record provider request, acquisition, ready, first confirmed
payload, session continuity, delivered rate, loss, duplicates and tail delay.

- **Pass.** The P2 reviewer runs A alone, B alone, A to B and B to A on the same replay workload.
  With request, ready and first payload at seconds 10, 12 and 13, report 2 s to readiness and 3 s to
  payload. A synthetic 4 s payload limit passes. Keep the result labelled replayed.
- **Fail.** A reverse transition taking 5 s violates that example limit. An untested firmware
  version or missing operator approval cannot inherit a passing interoperability decision. Retain
  the result for the original profile.

**Physical acceptance.** Obtain agreement with each operator for the specific equipment, interfaces,
test conditions and quality limits. On actual terminal and hub hardware demonstrate service with
each provider and transitions in both directions. Compare measured service interruption, continuity,
latency, loss and goodput with the agreed limits. A clean simulation leaves this decision open.

### C13 - Shared positioning, navigation and timing

`shared-pnt` supports programme P3. A receiver engineer connects observations, an estimator, orbit
and clock sources, calibration and independent truth to one versioned position, navigation and
timing (PNT) service. Deliver epoch, time scale, position, velocity, reference frame, clock offset,
uncertainty, observation age, mode and integrity flags to different platforms. Preserve invalid and
stale solutions as flagged records. Measure position and time error, availability, continuity and
reacquisition against held-out truth.

- **Pass.** The P3 reviewer feeds one synthetic solution stream to two different platform adapters.
  At a common epoch, an Earth-fixed position residual of `(3,4,0)` m gives 5 m error. A clock
  residual of -20 ns has absolute error 20 ns. Both consumers must preserve units, sign, epoch and
  integrity flags. Repeat without the independent clock reference. Both consumers must flag timing
  accuracy as indeterminate while preserving the independently verified position result.
- **Fail.** A missing reference, stale ephemeris or invalid observation must not yield a valid
  accuracy claim. Geometry, a simulated observable or a provider name alone cannot establish rights
  or signal usability. A receiver cannot certify its own reference clock.

**Physical acceptance.** Verify signal access rights separately from experimental suitability.
Record authorised receiver observations on a bench, run the estimator against independent position
and time references and demonstrate the common service on at least two platform types under agreed
error and outage limits. Keep LEO contribution distinguishable from other aids. Do not use the PNT
system under test as the sole calibration reference for other programmes.

### C14 - Monitoring over HSN

`monitoring-delivery` supports programme P4. A monitoring application follows source readings
through local storage, hybrid transport, processing, publication, API retrieval and consumer
acknowledgement. Start with environmental telemetry. Support infrastructure condition and safety
alerts through profiles with their own validation, transformation, freshness and deadline rules.
Give products stable IDs and versions. Preserve lineage and completeness rules for aggregate
products. Expose product lookup and idempotent receipt registration through the versioned API.

Score each eligible observation once, including unsent readings. For one-to-one products compare the
earliest valid consumer receipt delay interval with the inclusive deadline. Its upper end at or
below the limit proves timely delivery. Its lower end above the limit proves late delivery given
complete prior logging. A straddling interval or a relevant log gap is indeterminate. Without a
receipt, distinguish a confirmed miss through deadline from an early cutoff (censored). Count
subsequent distinct receipts as duplicates.

For N eligible observations, T definitely timely and U still possibly timely, report bounds T/N and
(T+U)/N. Compare unrounded fractions. Pass an inclusive target if the lower bound meets it, fail if
the upper bound falls short, otherwise report `indeterminate`. Zero eligible observations give
`indeterminate`. Apply the same rule to C10. For aggregate products, report the fraction of expected
products received correctly in addition to input completeness. A zero denominator yields no
percentage. Age of information uses the newest valid observation received so far.

- **Pass.** The P4 reviewer reproduces F3, including 1,170 unique receipts. A delayed older reading
  stays in history and cannot replace a more recent current value. Replaying the same receipt event
  does not create another product. In a separate F3 replay replace the only consumer receipt for one
  timely observation with a hub acknowledgement. Expect 1,139 timely, 30 late, 31 missing and 12
  duplicate receipts.
- **Fail.** A hub acknowledgement, API publication without user receipt, invalid product or
  incomplete aggregate cannot count as confirmed delivery. Expose the last verified stage and
  missing evidence.

**Physical acceptance.** Deliver a product from a real sensor through the declared hybrid path,
processing service and API to an identified authorised consumer. Correlate timestamps, version,
content checks and user-side receipt. Assess each claimed monitoring profile against its own target
and report failures as well as successes.

### C15 - Open adapter conformance

`adapter-conformance` lets an external contributor integrate a new catalogue, operator, receiver,
sensor or consumer implementation. The contract maintainer supplies versioned schemas, units,
example manifests, a synthetic trace, expected results, error codes and a local compatibility check.
Declare supported methods, capabilities, data rights, units, clock domains and compatible contract
versions. Use explicit data exchange and isolate executable components. No adapter may require a
change to the core model merely to identify a new provider.

For each programme, check a valid synthetic example and reject an incompatible version offline. For
P1 and P3 also verify a complete file exchange using synthetic restricted data. Bind each permission
to the programme, recipient, allowed operations, artifacts and validity period. Verify it against
the custodian's current authorisation before import or export. A bundle cannot grant itself access.

| Controlled exchange | Authorised recipient | Summary-only recipient |
| --- | --- | --- |
| P1 hybrid network | Import the permitted hop trace and reproduce the two consecutive ISLs in the simulated F4 route. | Report the permitted hop count and simulation label. Withhold hop IDs and raw traces. |
| P3 shared PNT | Import the permitted solution and independent truth records and reproduce the 5 m and 20 ns absolute errors. | Report the permitted errors and synthetic origin. Withhold receiver identifiers, raw observations and truth records. |

Reopen each permitted bundle offline and compare its results with the source report. For a
restricted summary verify redaction throughout the files and manifest, identify withheld categories
and mark independent replay unavailable. Repeat with an expired permission and with a P1-only grant
applied to P3. Deny the affected operation without publishing files or changing the previous result.
Real exchanges require separate permission from the relevant custodians.

- **Pass.** An independent contributor replaces one fixture reader with a second implementation.
  Both produce the same canonical observation IDs, timestamps, units and F3 totals without network
  access, proprietary data or changes to the evaluator.
- **Fail.** A new major version, a millisecond unit tag on a seconds field, missing permission scope
  or duplicate conflicting ID causes rejection before publication. Preserve the working adapter.
  Passing technical checks confers no operator approval.

Distribute only materials cleared for release. Track provenance and licences separately for data,
schemas, fixtures and software components, including Hypatia dependencies. A partner can share a
conformance report while retaining restricted measurements locally.

### C16 - Engineering qualification and production readiness

The [engineering qualification architecture](engineering-qualification.md) describes the workflow,
components and validation pilot.

`engineering-qualification` helps an engineer answer three questions before reserving a test rig,
repeating a journey or reviewing a pilot lot. What changed since the reference build? Which checks
must run again? Which units and claims still lack evidence? A programme manager can open a result
and trace each recommendation to a requirement, a configuration difference and a test record.

The four profiles below are reusable across programmes. A programme can use several profiles, and a
profile can serve several programmes. Keep programme membership separate from P1-P4, which remain
the original demonstration cases. C16 is a separately reviewed extension. It adds no prerequisite to
the approved first software release.

#### Configuration and evidence

Use the existing [revision and run model](#scenario-and-run-contract),
[evidence rules](#evidence-contracts) and [adapter checks](#c15---open-adapter-conformance). An
engineer imports permitted files through the CLI or API, selects reference and candidate revisions
and requests a comparison. Both entry points return the same report. A second engineer can replay
the evaluation offline from a permitted bundle.

| Versioned input or output | Owner and minimum contents |
| --- | --- |
| Build record | Configuration engineer records product revision, hardware and firmware, component and supplier revisions, bill of materials, process, site, calibration, host interface and applicable service profiles. Map pseudonymous unit IDs to as-built revisions and lots, including dated substitutions and rework. |
| Test plan | Test lead freezes hypothesis, requirement IDs, dependency map, changed factors, controlled variables, repetitions, acceptance limits with units and direction, uncertainty rule, required evidence class, reference instruments and missing-data policy before scoring. |
| Trial records | Test engineer binds each attempt to a unit, build, procedure, fixture revision, instrument calibration validity, environment, time base, input hashes and raw trace references. Preserve failures, interruptions and later retests separately. |
| Qualification report | Evaluator writes versioned JSON and a per-check CSV under the run manifest. Include both builds, affected units and lots, cause paths, paired counts, exclusions, values, deltas, limits, evidence class, verdict, missing evidence, proposed retests and links to every source attempt. |
| Disposition | Authorised engineering or quality lead records the exact report digest, role, decision, rationale, scope and expiry or review trigger. A correction supersedes a decision without changing its historical record. |

Identify partners, service networks, equipment and hosts by opaque IDs and immutable profile
revisions. Keep names and private mappings in access-controlled configuration. Bind interfaces,
capabilities, operating limits and current rights to each profile. Renaming a display label
preserves identity. Replacing a partner or interface creates a new binding even if the label stays
the same. Never inherit credentials, data permissions, interoperability decisions or physical
acceptance. Recheck access on replay and export. If a reference is no longer permitted, report
unavailable evidence and retain only allowed provenance.

#### Selecting retests after a change

1. Compare the two resolved configurations, including supplier, firmware, calibration, process and
   test definition. Match trials by the frozen controls. Separate unmatched trials and list
   confounders. A changed route and changed firmware together cannot establish a firmware effect.
2. Follow each change through components, subassemblies, interfaces and requirements to dependent
   checks. Intersect with as-built records to list affected units and lots. Include transitive
   dependencies and show the path. Merge duplicate retests while preserving each reason. A narrower
   selection requires a complete reviewed map.
3. Classify each check as `retest`, `review` or `reuse-candidate`. A known dependency requires a
   retest. Missing lineage, a cycle, an unclassified change, incompatible controls or expired
   evidence requires review across the uncertain scope. Preserve known retests even if another path
   is uncertain. Only unchanged checks with valid, in-scope evidence may be proposed for reuse. The
   responsible reviewer must explicitly accept reuse.
4. Score each applicable requirement against its frozen rule. Keep absolute limits and relative
   regression limits separate. Missing required observations or uncertainty spanning the limit
   cannot yield a pass. Require all mandatory checks to pass for a positive recommendation. Any
   failure blocks it. Otherwise unresolved items leave the recommendation open. Changing limits
   creates a new evaluation and preserves the earlier result.
5. Show the engineer what to collect next. Attach a corrective action and a new attempt to the
   original failure. Preserve first-pass statistics. Reimporting the same event has no effect.
   Reject conflicting IDs and incomplete imports before publication. A later field incident reopens
   the affected scope for review without silently reversing a prior decision.

**Change-impact control.** In one synthetic lot, units 01 and 02 retain component X. Units 03 and 04
substitute Y on a board. The board's thermal requirement depends on that component. The enclosure
inspection is independent and has current evidence. Require one thermal retest definition covering
03 and 04, with the component-to-board path and lot ID. Propose the enclosure check for reuse only.
Remove the board mapping and require review of the unresolved scope. A report clearing the lot or
omitting affected units fails. Repeat with an unchanged label and a replacement partner. Require new
authority and review of all affected interface claims.

#### Profile A - Mobile multi-constellation terminal

Start with two independently configured low Earth orbit (LEO) constellations. Use
[C04](#c04---terminal-switching) and [C12](#c12---multi-constellation-access) on a versioned journey
with time, position, velocity, attitude, obstruction mask, mounting, radio configuration and offered
traffic. Compare each service alone and both transition directions under matched conditions.
Distinguish satellite handover, provider switch and loss of eligibility. Measure request-to-ready,
first confirmed payload, interruption, goodput, loss, duplicates and failed acquisitions by route
segment and direction. Report simultaneous radio readiness separately.

**Control.** With the C12 synthetic four-second payload limit, require a three-second forward pass
and a five-second reverse failure. The combined claim fails even if the pooled mean equals the
limit. A missing reverse trial cannot certify both directions. A replay grants no approval for
operation on a network.

#### Profile B - Local production of an existing GEO terminal

For joint production of a geostationary (GEO) terminal, compare the authorised reference design and
a locally assembled variant against the same test specification. Record transferred and locally
sourced parts, tooling, assembly steps, calibration and test station revisions. Compare a shared
reference unit across stations before attributing differences to builds. Require a signed comparison
rule for each critical characteristic. A station outside tolerance puts its affected results under
review. Keep partner drawings and raw measurements within their permitted scope. Give each partner a
separate view of the approved characteristics, deviations and sign-offs. Withhold restricted
drawings and identify any equivalence claim that cannot be verified from the shared evidence.

For a frozen pilot cohort, report first-pass yield as distinct units passing all mandatory checks on
their first attempt divided by all units entering test. Report final accepted fraction separately at
a fixed cutoff. Count pending, failed, reworked and scrapped units explicitly. Show sample size,
defect categories, cycle time per station and repeat-test load. A missing first attempt blocks a
definitive yield claim. Zero entrants give no percentage. Compare measured station throughput with a
declared target and shift duration before recommending a larger lot.

**Control.** Ten entrants with eight first passes, one successful rework and one scrap give 80%
first-pass yield and 90% final acceptance. Reimporting the rework changes neither figure. At a
synthetic 85% first-pass minimum the lot misses the target. A final count of nine cannot erase the
shortfall.

#### Profile C - Stability of a moving terminal

Hold one LEO service profile fixed to isolate changes in firmware, antenna mounting or tracking
configuration. Replay the same journey against both builds. Align time-stamped motion, pointing
error when available, link state, handovers, restarts and application receipts. Stratify by speed,
turns, obstruction and handovers. Separate observed associations from demonstrated causes. The test
lead defines outage start, stable recovery, observation gaps and segment boundaries before
collection.

Report confirmed outage count per observed hour, longest interruption, recovery distribution, loss
and availability bounds. Unknown intervals remain visible in the requested duration. Right-censor an
interruption without confirmed recovery. Never classify a logging gap as healthy service. Divide
known service time by requested duration for the lower bound and add unknown time to the numerator
for the upper bound. Count overlapping outages once. With no observed time, report no outage rate.

**Control.** In a fully observed 600 s replay, two separate four-second outages become one
six-second outage. Availability improves from 592/600 to 594/600, yet the candidate fails a
synthetic five-second maximum interruption. Remove recovery evidence and require a censored
duration. A known lower bound above the maximum still fails.

#### Profile D - Affordable timing and positioning module

Extend [C13](#c13---shared-positioning-navigation-and-timing) to two replaceable host interface
profiles representing two existing terminal families. Freeze connector and protocol revision,
electrical limits, time and position formats, latency budget and invalid-data signalling. Record the
module, oscillator, firmware, calibration and host revisions. Test startup, loss of the normal
synchronisation input, holdover, reacquisition and stale or invalid output on each host. Keep an
independent calibrated reference running during holdover.

Report signed time offset, maximum absolute time error, drift over the declared interval, position
error, time to valid output, recovery time and power by mode and temperature band. Reuse profile B
for pilot yield and rework. Report cost per accepted unit from the same cohort's declared material,
assembly, calibration, test, rework and scrap costs without double counting. Freeze currency,
quantity, cost basis and ceiling. Missing costs or zero accepted units leave the affordability claim
open. A lower cost cannot compensate for a failed accuracy or interface check.

**Control.** Use the C13 signed offset and position controls on both hosts. During a synthetic 60 s
holdover, peaks of 80 ns and 120 ns against a 100 ns ceiling pass only the first host. Removing
independent clock truth makes timing indeterminate while preserving independent position evidence. A
complete cohort cost of 900 cost units for nine accepted modules gives 100 per accepted unit.
Dividing by ten entrants would understate the cost. Replacing the second host requires its own
integration verdict.

#### When measurements arrive

For a prediction that needs physical validation, record the prediction, model and build revisions,
applicable conditions, observable, units, reference instrument, uncertainty rule and comparison
tolerance in the test plan. Freeze these details before inspecting observations. Identify who can
supply the missing evidence. Keep the model result available while the physical check is `not_run`.
If observations are incomplete, report exactly which comparison remains indeterminate.

When permitted measurements arrive, verify provenance, current rights, calibration, clock alignment
and matching conditions. Create a linked evaluation with its own input digest. Show predicted and
observed values, signed residual (observed minus predicted), uncertainty and separate verdicts for
model agreement and the product requirement. A missing prediction leaves model agreement untested
without suppressing a valid product measurement. A mismatch triggers review of the affected
assumptions and dependent recommendations. Preserve the original prediction. If the team fits a
revised model to those observations, test it on independent held-out trials before claiming
agreement.

A C10 tipping-point result can export a draft test-plan entry. It carries the prediction, model and
build revisions, the bracket, the observable, units and the timing uncertainty needed to tell the
bracket ends apart, linked to the source report digest. The draft has no authority. The test lead
edits, freezes and approves it as an ordinary test plan before inspecting any observation. **Handoff
control.** Exporting the F5 combined bracket between 20 s and 21 s gives a draft for the interval
from loss of usable service to resumed service. The draft covers each switch direction, A to B and B
to A, separately, with the offered load and a required expanded uncertainty (k = 2) below 0.5 s,
half the 1 s bracket width. Editing the draft after observations are inspected creates a new
evaluation and leaves the original prediction unchanged.

**Offline control.** Use invented records throughout. For profile D, freeze the first host's 80 ns
prediction, a 10 ns absolute agreement tolerance and the 100 ns product ceiling, with zero fixture
uncertainty. Withhold the trace, then supply a synthetic replay with a 95 ns peak under the same
conditions. The +15 ns residual fails agreement even though 95 ns passes the example ceiling. A
trace from a different host cannot resolve this comparison. Replaying any of these fixtures leaves
physical acceptance open.

#### Evaluation and limits

The software audit uses synthetic data for all four profiles. The pilot measures the reviewers' work
on these cases and requires no programme hardware logs. A second reviewer must reproduce the exact
retest set, every negative control and report totals offline without manually joining files. Measure
elapsed review time, manual joins and missed mandatory checks against a manually prepared reference
on the same cases. Claim faster execution only when repeat review takes less time with zero missed
checks. Retain discrepancies and the baseline when it does not.

For real use, the responsible programme and quality leads must supply approved test methods, sample
sizes, limits, calibration evidence and scope for each stage. Synthetic examples set no product
limit. Separate simulation, replay, bench, field and production records. Preserve the existing four
claim classes for their defined uses. Record terrestrial field and factory observations as
separately versioned measurement records with provenance, never as flight evidence. An unsupported
evidence type blocks the affected claim. No automated factory control, procurement, lot release,
certification or live equipment access is authorised.

## Evaluation and owner decisions

### First release acceptance

| Check | Evidence required | Stop condition |
| --- | --- | --- |
| Source and replay | Import one complete authorised group and one independent comparison snapshot. Record counts, exclusions and time cutoff. Re-run the pinned point comparison offline. | A refresh changes a frozen result, an ID is lost or an input is unavailable without warning. |
| Scientific integration | Pinned builds actually run all three engines on the first integrated example. Retain an independent reference comparison and the F4 negative trace. | A stub, skipped runner, unexplained missed event or unlabelled mobility mismatch substitutes for a required test. |
| Orekit-driven mobility | Require the intact F4 receipt, the shifted contact and denied transmission, with C09 simulator traces and residuals for both adapter runs. | Native fallback, forwarding-only changes, unmatched events, out-of-tolerance results or missing packet evidence block release. |
| Sizing evidence | Retain F2 and F5 assumed-service results and the loaded F4 comparison of C10 predictions with the native C09 trace. | A missing or failed loaded check, an accepted two-tick shift or a claim that F4 validates the full sweep blocks release. |
| Interactive workspace | Run the C06 offline F4 selection check in both views and verify the F1 export at both playback speeds. | Either view is unavailable offline, the selection diverges or the exported connected time differs from 3,580 s. |
| Computed-contact decision | Run F6 with Orekit and Brahe contacts, its negative control and the assumed-versus-computed comparison. | Contacts outside tolerance, a verdict difference between engines, a setup margin under 30 s, an unpredicted change in the control or an assumed-window result presented as computed. `unsupported` contacts from either engine leave this row open. |
| Decision tools | Reproduce the C10 tipping-point, run-difference and cost controls on F2 and F5. Run `hsn-kit reference` offline on the engine-free fixtures. | A missed or interpolated change point, a miss without a cause, a cost figure from incomplete inputs or a `not_run` fixture reported as a pass. |
| Product decision gate | Record the manual baseline, the planner result against the success threshold and the status of each stop rule. | A missing baseline or record. A failed threshold or triggered stop rule goes to the owner and does not withhold verified claims. |
| Planning value | A reviewer predicts F1-F3 and F5, verifies identical F2 observation keys across the four F5 policies, identifies a binding resource and explains the effect of one parameter change. | Only geometry is available, the workload differs across policies, results cannot be reconciled to the ledger or a synthetic result is presented as field capacity. |
| Programme evidence | Require four passing reports covering P1 recovery, P2 switching in both directions, P3 shared PNT and P4 consumer delivery. Check evidence classes and permission scope. | Any missing report, skipped case, incorrect verdict or unsupported physical acceptance blocks release. |
| Partner exchange | Run C15 offline conformance checks for P1-P4 and the controlled bundle and redaction checks for both P1 and P3. | A missing check, unauthorised disclosure, permission applied across programmes or false replay claim blocks release. |
| Portability and recovery | Exercise a second adapter, an invalid import, a cancelled attempt, a stale worker and a restricted export. | An earlier result is overwritten, invalid data become current or restricted inputs escape. |
| Performance | On named hardware measure a proposed 24 h run for 100 objects and 10 sites, including peak memory, runtime, disk use and first displayed frame. Also measure one high-miss run difference with its cause replays and storage. Reconcile with a small brute-force subset. | A configured host budget is exceeded or filtering loses a valid event. Record the actual budget before running this test. |

Before scoring, the engineering reviewer freezes a fixture manifest per supported profile with input
digests, expected outputs, tolerances and host limits. For performance use a cold point comparison,
10 s state output and independent event detection. Time submission to publication and opening to
first usable frame separately. Compare the first two sites and first ten objects against unfiltered
events. Missing limits or missing fixtures leave the gate open. Full-group acquisition is a separate
authorised check. Ordinary CI uses synthetic responses.

Keep ordinary tests deterministic and network-free. Separate service integration, heavy scenarios
and authorised external trials. A test double can verify a contract in fast CI. Acceptance of a
scientific integration requires actual execution on a declared compatible host. Pin the exact engine
builds, data bundles, toolchains and seeds. Compare canonical scientific results within declared
tolerances, excluding execution IDs and wall-clock metadata. Preserve unsuccessful trials.

### Product decision gate

Correct fixtures show that the software works. This gate checks that it helps a planner decide and
names the results that stop further investment.

**Manual baseline.** Before release verification, an analyst who has not used HSN Kit answers one
decision case with the current workflow: catalogue pages, a separate orbit tool and a spreadsheet.
When the owner supplies no analyst, an engineering reviewer who has not used HSN Kit does this. The
baseline analyst is never the person who produces the reference evaluation, and must not have seen
the case's expected values, including those printed for F6. Record elapsed working time, per-device
verdicts and located misses. Use an owner-supplied redacted case, or F6 when none is supplied.
Before the planner starts, the engineering reviewer produces and freezes the reference evaluation of
the case: expected verdicts, failing devices and expired observations.

**Success threshold.** On the same case, a planner who did not build HSN Kit must meet all of these
within one working day of receiving the inputs, excluding installation:

- Produce the same deliverables as the manual baseline, per-option aggregate and device verdicts,
  failing devices and expired observations, in at most 50% of the baseline elapsed time. Only these
  shared deliverables are timed against the baseline.
- Miss no failing device and no expired observation found by the reference evaluation.
- Also produce a tipping-point bracket or a `no_transition` result over the declared range for at
  least one assumption, and the C10 measurement priority.
- Let a second planner reproduce every count offline without manual joins.

The owner records whether the result confirmed or changed the planning decision. A confirming result
still counts.

**Stop rules.** S1-S3 stop expansion beyond the verified first release until the owner records a new
decision. S4 returns a release-boundary question to the owner.

| ID | Result that stops | Consequence |
| --- | --- | --- |
| S1 | The manual baseline reaches the same verdicts and misses in equal or less time. | Keep F1-F6 and C10. Fund no further engine or workspace work. |
| S2 | Across every owner-supplied case, computed contacts never change an aggregate, device or combined verdict relative to planner-style assumed windows, and every tipping point lies outside the realistic range. Before the review the programme lead freezes that range and a maximum step for each swept parameter. Only sweeps that meet this coverage count. Without a declared range, or wherever an interval bounded by a `not_run` or indeterminate point remains, S2 cannot trigger and stays open. | Freeze orbit and packet fidelity at the current gates. Prioritise workload and switching measurements. |
| S3 | No owner-supplied decision case exists at release verification. A missing cost profile alone only withholds economic figures. | Ship the fixture-verified tool, withhold field sizing and start no new capability work until a case arrives. |
| S4 | A pinned engine cannot build and run its fixtures on the declared host within a two-week engineering timebox. | The owner decides the release boundary for that profile, as the open questions require. No release gate is narrowed without that decision. |

The gate tests value, not correctness. A failed gate never turns a passing scientific claim into a
failure. A passing gate grants no field, operator or economic claim.

### Open questions and decision owners

| Question | Owner and evidence | If unresolved |
| --- | --- | --- |
| For later field calibration, which real workload and acceptable loss by device or site? | Planner supplies a redacted recent case, current effort, costs, deadline, consumer semantics and target. | First-release fixture comparisons can proceed. Withhold field sizing and investment advice. |
| Can the pinned engines support the common profile on the intended workstation? | Engineering lead records an actual build, valid comparison, resource envelope and one induced failure. | Narrow the unsupported profile explicitly or revisit the release boundary. Never report a skipped engine as validated. |
| Can the partner expose a qualifying flight path and switching logs? | Trial owner obtains permitted route evidence and per-operator terms for P1 and P2. | Limit the claim to observed endpoint behaviour or simulation. |
| Which signals, platforms, independent clocks and consumer profiles are authorised? | P3 and P4 leads document permissions, independent truth, quality limits, deadlines and acknowledgements. | Keep affected physical claims open. Do not infer a threshold from fixture data. |
| Which decision case, cost profile and analyst does the product decision gate use? | Owner and planner supply a redacted case, an optional cost profile and an analyst for the manual baseline. The programme lead declares the realistic range and maximum step for each swept parameter. | Use F6 and an engineering reviewer for the baseline. Without a case, stop rule S3 applies at release verification. Without a range, S2 stays open. |
| Which artifacts can be shared? | Project and data owners specify licences, redistribution rights and redaction for each source and dependency. | Keep restricted inputs private and use synthetic conformance examples. |

Approval establishes the release requirements. Engineering measurements, physical evidence and
permissions remain open until their respective evaluations.

### Technical references

- [Orekit artifact](https://central.sonatype.com/artifact/org.orekit/orekit) and
  [Orekit 14 data contexts](https://test.orekit.org/site-orekit-14.0/data/contexts.html) define the
  primary runtime and auxiliary-data boundary.
- [Brahe SGP propagation](https://docs.brahe.space/latest/learn/orbit_propagation/sgp_propagation.html),
  [OMM support](https://docs.brahe.space/latest/learn/ccsds/omm.html) and
  [access constraints](https://docs.brahe.space/latest/learn/access_computation/constraints.html)
  describe the comparison interfaces.
- C02 and C09 link the reference vectors and native simulator formats. C05 records acquisition rules
  in each source profile. Retain exact versions and retrieval dates with each run.

## Reproducible environment

HSN Kit uses Python 3.12 or newer, `pyproject.toml`, committed `uv.lock` and Make. Local
development and GitHub Actions share the locked development environment and checks. Caches follow
`DATA_DIR`. The shared helper uses `UV_LINK_MODE=copy` when cache and checkout reside on different
filesystems.

**Boundary.** This existing contract covers Python dependencies and checks. The proposed JVM, Brahe,
native network, database and web toolchains need their own pinned environments and acceptance
evidence.

**Evaluation.** A clean checkout reaches `make bootstrap` and `make ci`. A missing command, stale
lock, unsupported interpreter or failed gate must be identifiable without silently changing the
environment.

## Project identity

[HSN Kit](https://github.com/volod/hsn-kit) is Hybrid Space Network Kit. Install the Python
distribution `hsn-kit` and import `hsn_kit` from `src/hsn_kit/`. The product command is `hsn-kit`.
The checkout planning command is `hsn-kit-plan`.

**Boundary.** Setup covers identity, layout, contributor steering and the reviewed first product
plan. The owner approved the reviewed setup and task order, as recorded in the
[setup record](../impl/records/0002-project-identity-personalize-template-project.md#acceptance-evidence).
The [release boundary](#proposed-first-release) and
[evaluation criteria](#evaluation-and-owner-decisions) remain those of approved revision 11.

**Evaluation.** Verify `hsn-kit info` against the typed import and installed metadata. Check both
entry points, the source archive, wheel, contributor instructions and active links. After setup
acceptance the plan exposes eligible product work.

## Documentation and planning integrity

`AGENTS.md` governs contributors. This document owns product promises. The plan owns open work.
Current-state pages describe available behaviour. Numbered task records preserve contracts and
evidence. The closed-research register in `docs/impl/future-research.md` records a closed question,
evidence-backed answer, reopening condition and directions to avoid repeating. A named reopening
task must still be open.

Open dependencies may cross lanes. Select eligible required work before optional work, then use
registry and document order. Verify external prerequisites manually. End each required or optional
set with one independent group audit that depends on the whole set. The optional audit also waits
for an open required audit. Use a fresh reviewer with a different model or reasoning effort. The
owner verifies independence and resolution of findings.

**Boundary.** Structural checks cannot decide scientific validity, business value, partner
permissions or the strength of completion evidence.

**Evaluation.** Valid plans schedule eligible tasks or report waiting lanes. Invalid links, unknown
IDs, missing fields, cycles, incorrect ordering, premature audits and malformed closed-research
records must produce actionable failures. A negative research conclusion requires evidence and a
specific reopening condition.

## Capability Registry

The three shipped rows describe development tools. The remaining rows cover shared contracts,
first-release capabilities, their combined verification and the separate C16 extension. The
[forward plan](../impl/plan.md) follows this order within each lane. Each planned row needs its own
evidence and independent audit. Regional estimates (C07) and physical programme milestones remain
outside the initial software release.

| # | Capability | Status | How it is evaluated | Implementation |
| --- | --- | --- | --- | --- |
| 1 | `reproducible-environment` | shipped | A fresh locked environment reaches the complete CI gate without manual repair | [Development guide](../guide/development.md) |
| 2 | `project-identity` | shipped | Installed import, both commands, wheel and source archive agree on HSN Kit | [Product core](../impl/current/product-core.md) |
| 3 | `documentation-integrity` | shipped | Link, registry-plan, lane, metadata, ordering, prerequisite, group audit, forward-language, closed-research, records-index and code-fence checks pass on fixtures and the repository tree | [Documentation checks](../guide/development.md#documentation-checks) |
| 4 | `scenario-contracts` | planned | Equivalent drafts hash alike, invalid fields fail before scheduling and prior revisions survive conversion | - |
| 5 | `reference-profiles` | planned | Frozen synthetic manifests, including closed-form F6 contacts, specify expected counts, controls and resource limits before scoring | - |
| 6 | `run-lifecycle` | planned | Concurrent submits create one run, stale workers lose publication and expired inputs block replay | - |
| 7 | `catalogue-revisions` | planned | Two acquisitions retain one payload and lossless IDs, excluding post-cutoff data | - |
| 8 | `orbital-geometry` | planned | Near and deep vectors meet 10 m and 0.01 m/s with LEO, MEO, GEO and refined passes | - |
| 9 | `orbit-comparison` | planned | Nonempty matched passes meet state, elevation and time limits. A two-second shift fails | - |
| 10 | `point-coverage` | planned | F1 gives 60 minutes and 55-60 under masking. Disconnected spacecraft never prove service | - |
| 11 | `terminal-switching` | planned | Four F1 switches leave 3580 s. A 3 s alternative cannot complete 5 s acquisition | - |
| 12 | `workload-ledger` | planned | F2 freezes 1200 observations, 76800 bytes and deterministic FIFO predictions before trace inspection | - |
| 13 | `monitoring-delivery` | planned | P4 F3 gives 1140 timely and 1170 unique receipts. A hub substitution drops timely to 1139 | - |
| 14 | `packet-simulation` | planned | F4 native, cut, loaded and Orekit-driven runs expose actual hops, waits, link changes and receipts | - |
| 15 | `iot-dimensioning` | planned | F2 passes 60 and fails 61, F5 gives 900/700/1200/1160 and rejects device starvation. F6 computed contacts give 900/900/1200 and the assumed windows 915 | - |
| 16 | `decision-evaluations` | planned | F5 sweep brackets 20-21 s with device changes to 30 s, 40 misses carry `switch_delay`, 300 extra timely cost 2.00 each and 60 against 100 devices is refused. A crash after the last child yields one report | - |
| 17 | `scenario-inputs` | planned | Equivalent edits agree. Two due clients fetch once and non-200 or invalid data suspend polling across restart | - |
| 18 | `comparison-workspace` | planned | R1 and R2 selections agree offline across both views. F1 exports retain 3580 s at both speeds. Diff and sweep panels discard stale responses | - |
| 19 | `orbital-relay-evidence` | planned | P1 traces consecutive ISLs and recovers in 3 s. Truncation at 14 s censors recovery | - |
| 20 | `provider-interoperability` | planned | P2 records 2 s ready and 3 s to payload, and rejects the 5 s reverse transition | - |
| 21 | `shared-pnt` | planned | P3 preserves -20 ns and 5 m for two consumers. Missing clock truth invalidates timing alone | - |
| 22 | `adapter-conformance` | planned | Independent F3 reader agrees offline, P1-P4 reject unknown majors and P1/P3 bundles enforce scope | - |
| 23 | `release-verification` | planned | A second planner locates 40 F5 misses offline. The reference command reports every fixture. F6, authorised replay, performance and the full release matrix pass. The decision gate result is recorded | - |
| 24 | `engineering-qualification` | planned | Resolve affected units and retests, reject stale approvals, reproduce four positive and negative profiles offline, preserve first-pass yield and keep exported measurement drafts without authority | - |

## Extending This Specification

Describe a new need in the user's terms. Amend the owning design boundary, exclusions, success
signal and valid negative outcome before implementation. Add a `planned` row together with its tasks
and independent audit. After evaluation, document available behaviour and apply the
[completion workflow](../guide/planning-workflow.md#completion-transition). Mark a capability
`shipped` only after the required audit and link its implementation. A shipped capability may still
have optional work.

## Specification and plan integrity

The registry and [implementation plan](../impl/plan.md) must agree. Every task belongs to a
registered group, has the required fields and uses the appropriate lane. Each planned capability has
open work. Each shipped capability has an implementation link. Each lane respects registry order and
places required work before optional refinements. Dependencies must name open tasks, remain acyclic
and keep required work independent of optional changes. Group audits cover their full sets. Closed
research uses the prescribed four parts in order and references only open reopening paths.

## Success criteria

The owner can predict a passing result and a failure for each proposed capability and decide exactly
which claims belong to the first release. A maintainer can distinguish approved scope, remaining
work, available behaviour and unresolved evidence from repository files alone.

HSN Kit succeeds for a planner when a second reviewer can replay the same observation stream,
explain a changed delivery result, identify a resource limit and trace an individual product back to
the source. Each physical programme succeeds only when its own evidence conditions are satisfied.

The product succeeds for the owner only when it meets the
[product decision gate](#product-decision-gate) threshold. A triggered stop rule takes precedence
over new capability work.

For C16, an engineer must be able to trace a build change to specific units and mandatory retests,
distinguish proposed reuse from approval and reproduce the decision after a partner replacement.

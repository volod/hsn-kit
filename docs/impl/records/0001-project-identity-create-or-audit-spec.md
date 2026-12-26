# Review of the HSN Kit specification

## Work contract

```text
#### create-or-audit-spec

Establish what the owner wants to ship and how to tell whether it works.

- Serves: `project-identity` -- [Project identity](../design/spec.md#project-identity)
- Agent status: HUMAN-GATED
- Dependencies: The owner supplies intent, any existing requirements and safe examples. The agent
  inventories inputs and brings gaps and conflicting choices to the owner.
- User-visible outcome: The owner can walk through a first release, identify what is excluded and
  decide acceptance from concrete examples.
- Scope boundary: Create a spec if only starter text exists. Audit and amend supplied material
  in place where possible. Preserve confirmed decisions. Defer renaming, product tasks and code.
- Data and artifact paths: `docs/design/spec.md`, supplied design sources and the
  [numbered task record](../guide/planning-workflow.md#record-file-naming).
- Execution path: Follow [spec discovery and audit](../guide/project-start.md#approve-the-spec).
  Trace requirements to evidence, challenge scope and review feasibility, contracts, failure modes,
  migration and evaluation. Keep candidate IDs in the design text until task generation. Preserve
  the working registry and the anchors used by open work.
- Acceptance gates: Show the owner the proposed diff, gap resolutions and passing and failing
  examples per capability. Record explicit approval of the spec revision and release boundary.
  Leave unresolved decisions open. On approval follow the
  [completion transition](../guide/planning-workflow.md#completion-transition), including
  removing the downstream prerequisite, then verify `make plan-status` selects the second task.
- Documentation target: The [product specification](../design/spec.md). No product area ships here.
```

## Implementation and decisions

The review took the [specification](../../design/spec.md) from draft 1 to approved revision 10. It
preserved the Satellite IoT infrastructure objective, three engines, four programmes and
English-only workflow.

### Office hours and evidence

The owner's request and [decision sources](../../design/spec.md#decision-sources) set priorities.
The supplied draft is the only product document in this checkout. The earlier studies and
architecture are represented by its summary. No customer interview, actual cost, recent failed
deployment or measured trace was supplied. The starter establishes tooling only. Used the three
[project start reviews](../../guide/project-start.md#run-three-conversations) directly.

The decision is whether adding a second service helps a planner meet deadlines. In F5 the fast
hybrid gains 300 timely observations over A. The slow hybrid gains 260 with identical ideal
visibility. A spreadsheet can reproduce both counts today. A map cannot explain the 40 missed
deadlines. An offline ledger with linked traces lets a second planner locate them, change a rate and
repeat the decision. If they still need a manual join, the proposed release misses its goal. To
assess savings, obtain the last real case, workaround, time spent and budget before claiming
economic value.

### Product review

| Priority and source | Counterexample and consequence | Recommendation and clearance |
| --- | --- | --- |
| Resolved by Option A, walkthrough 3 and F4-F5 | One routed packet and one abstract FIFO sweep can both pass while no loaded packet case works. | Require one matched two-packet FIFO check on the intact native path. This verifies one contention mechanism. Keep sizing conditional. Full packet validation of every policy would require matching mobility, switching, rates and queues for each. |
| Resolved for synthetic sizing, C10 and C14 | Counting only generated packet events can turn 720/1,200 into 720/720. An aggregate pass can repeatedly exclude the same devices. | Freeze the expected population, receipt cutoff and target scope. Require the independent ledger and worst-device result. Keep a field target open. |
| Release breadth, C01-C15 | A globe, multiple encodings and full receivers could consume the first release without resolving the infrastructure decision. | Prove the three runners, offline comparison and four negative controls first. Keep the four software reports. Defer wider monitoring and estimator work. The owner retained the 3D globe alongside the 2D map. No file formats have been cut. |
| Authority, C05 and C15 | Synthetic tests can pass while a provider group cannot be retained or a partner cannot rerun the bundle. | Keep authorised acquisition and independent adapter evidence as separate release gates. No claim of an open distribution until rights are documented. |

### Engineering review

**Success trace.** Submit the frozen F5 revision at 30 s by CLI or API. One key yields one run. For
the burst at 900 s, service resumes at 930 s. Device 90 completes at 1,020 s, exactly on deadline.
Devices 91-100 expire. The worker reconciles 1,200 observations, 1,160 timely and 40 expired,
validates links and conditionally publishes. Execution succeeds while the 99% claim fails. At 5 s
all 100 in that burst finish by 1,005 s. Only the switching assumption changes.

**Failure trace.** If the lease expires after writing the ledger, the private attempt cannot
publish. The replacement uses the same revision and new attempt directory. A committed cancellation
defeats a late publish. Missing inputs or corrupt files block replay. Preserve the previous
manifest. No production clients or migration are evidenced. Reject incompatible majors, test
conversion and restoration on a prior fixture and respect retention even when it prevents replay.

**Feasibility.** [Orekit 14](https://central.sonatype.com/artifact/org.orekit/orekit), its
[data contexts](https://test.orekit.org/site-orekit-14.0/data/contexts.html),
[Brahe propagation](https://docs.brahe.space/latest/learn/orbit_propagation/sgp_propagation.html)
and [reference cases](https://celestrak.org/publications/AIAA/2006-6753/) support investigating a
common profile. [Hypatia](https://github.com/snkas/hypatia) computes native mobility. Its
[input format](https://github.com/snkas/hypatia/blob/master/satgenpy/README.md) assigns IDs by
order, expects a common epoch and keeps ISLs fixed. The native F4 baseline and cut control therefore
use two topologies. Confirm that a disconnected run can represent no route and record actual hops,
queue times and drops. A generator abort is no evidence of simulated loss.

One worker and versioned files suffice for the proposed study. Keep one authoritative publisher.
Delay PostGIS and extra services until measured need. Before claiming performance, name the host and
freeze wall time, peak memory, disk and first-frame budgets. A 24 h, 10 s grid has 864,000 states at
100 objects and 8,640,000 candidate site pairs at ten sites. This arithmetic gives no observed
runtime. Test access controls with a previously cached restricted export after permission
withdrawal. Enforce [CelesTrak policy](https://celestrak.org/usage-policy.php) across retries and
restarts.

### Capability predictions

These are review predictions against [C01-C15](../../design/spec.md#candidate-capabilities). Each
row pairs a positive control with the failure that the named reviewer must distinguish. They do not
certify implemented behaviour.

| Candidate | Expected positive result | Failure or missing evidence |
| --- | --- | --- |
| C01 | Two acquisitions, one payload, nine-digit ID intact. | Old epoch acquired after cutoff without publication evidence stays out. |
| C02 | Non-empty near and deep reference vectors within 10 m and 0.01 m/s. | Missing EOP blocks Earth-fixed claims. Name exact MEO and GEO cases before scoring. |
| C03 | F1 union 60 min, bounds 55-60 with the stated unknown. | Summing to 80 min or inferring a route from different spacecraft fails. |
| C04 | Four switches give 3,580 s. | A 3 s alternative cannot complete 5 s acquisition. |
| C05 | Two due clients cause one request. | A 301 or 403 suspends polling even after restart. No promotion. |
| C06 | F4 selection survives offline map and globe changes. The F1 export retains 3,580 s. | A delayed old response must never replace the new run. |
| C07, later | Weighted mean 25%, worst 0%. | Reject a self-intersection. Freeze area and convergence tolerances before regional claims. |
| C08 | Non-empty paired passes, each boundary within 0.5 s and states within the fixture gates. | One 2 s shift fails. Two empty sets cannot pass. |
| C09 | Both loaded native F4 packets arrive. The intact adapter run delivers and the shifted contact denies transmission. Separate fixed link gives 3 ms within one tick. | Missing route evidence, native fallback or forwarding-only changes cannot pass. |
| C10 | F2 passes at 60, fails at 61. F5 identifies all four loss bursts. Loaded F4 matches predicted waits within one tick. | Accepting a two-tick error, an unreconciled queue or an omitted unsent observation fails review. |
| C11 / P1 | Simulated route plus separate replay recovery in 3 s. | Ending at 14 s censors recovery. Endpoint receipts cannot certify flight hops. |
| C12 / P2 | Replay gives 2 s ready, 3 s to payload. | Reverse at 5 s fails the 4 s limit. Changed firmware needs new authority. |
| C13 / P3 | Both consumers report 5 m error and preserve -20 ns offset. | A self-referenced clock cannot validate timing accuracy. Freeze allowed ages before trial. |
| C14 / P4 | F3 has 1,170 unique valid receipts, 1,140 timely. | Hub-only ACK fails. Truncation at 3,360 s leaves 60 censored and 99% undecidable. |
| C15 | A second offline reader reproduces F3 IDs and counts. | Reject conflicting IDs, unit mismatches and unsupported major versions before publication. |

### Owner decision on sizing evidence

The owner selected Option A ("Implement option A."). Draft 3 requires F2 and F5 sizing plus one
loaded [native F4 check](../../design/spec.md#f4---integrated-orbital-path). C10 predicts the two
waits before C09 trace inspection. The check covers first-link contention only. The one-tick
tolerance and two-tick negative control are part of the approved examples.

### Owner decision on visualisation

The owner selected Option B for the first release.
[C06](../../design/spec.md#c06---visualisation-and-export) requires the interactive CesiumJS globe
alongside the interactive 2D map, synchronised timeline, comparison table, evidence and export. The
proposed offline check uses F4 for spatial selection because F1 supplies time intervals without
orbital positions. F1 remains the independent export check.

### Owner decision on workload

The owner selected Option A for the first comparison. Use the synthetic
[F2 workload](../../design/spec.md#f2---workload-and-capacity) for first-release sizing and hold its
1,200 observation keys fixed across F5 policies. Real traffic calibration comes later. The choice
grants no field capacity claim.

### Owner decision on delivery targets

The owner selected Option B. Require 99% aggregate timely delivery and a configurable per-device
minimum in [C10](../../design/spec.md#c10---satellite-iot-infrastructure-sizing). Rank populations
on the combined verdict. At a 23 s switch F5 passes the aggregate test but fails any device minimum
above 8/12. The owner subsequently selected Option B for the reference minimum. F2 and F5 require at
least 90% timely per device, or 11 of 12. At 20 s the last device meets all deadlines. At 21 s it
delivers 8 of 12 and the combined test fails despite 1,196 timely observations overall. Other
workloads retain a configurable minimum.

### Owner decision on programme acceptance

The owner selected Option A. All four programmes require executable simulation or replay cases,
negative controls and individually scored reports for the first software release. A missing
programme blocks release. The physical criteria remain separate and unchanged. Proposed controls
include truncating P1 recovery after two receipts, the existing P2 reverse transition above its
limit, withholding P3 clock truth and substituting a hub acknowledgement for one unduplicated P4
receipt.

### Owner decision on partner participation

The owner named P1 and P3 and selected clarification A. Keep open contracts, synthetic examples and
offline conformance checks for all four programmes. Require controlled data exchange for P1 and P3
in the first release. The proposed [C15 checks](../../design/spec.md#c15---open-adapter-conformance)
use synthetic restricted inputs, a permitted offline replay, a redacted summary and denial on
expired or out-of-scope permission. P2 and P4 software checks and all physical milestones remain
unchanged. No real data exchange or publication was authorised.

### Owner decision on engine coupling

The owner selected Option B. In draft 10, [C09](../../design/spec.md#c09---packet-simulation) and
[F4](../../design/spec.md#f4---integrated-orbital-path) require both native Hypatia and a validated
Orekit trajectory adapter in the first release. The native single-packet, cut-edge and loaded checks
stay mandatory. The proposed adapter control changes the orbital gateway trajectory while keeping
the offered packet and configured topology fixed. Delaying the first ground contact past injection
must change the measured position, contact time and packet outcome. This avoids relying on a mid-run
topology edit. A changed route without simulator-side position and link evidence fails. Both modes
remain simulations.

The additional work entails adapter maintenance, time and frame alignment, interpolation validation
and simulator instrumentation. If the selected build cannot expose or consume these states, the
release remains blocked pending a verified solution or an explicit owner scope change. No engine or
adapter was run during this design review.

### Remaining product evidence

The engineering lead
still owes real builds, fixture pins, residuals, failure traces and resource budgets at product
evaluation. Physical P1-P4 and redistribution decisions remain with the named authorities.

## Discovered work

None outside the design review. A separate change to `pyproject.toml` appeared during the session
and was left untouched.

## Acceptance evidence

Status: accepted.

The owner replied "I approve specification" to the final approval request for draft 10. This accepts
all eight recorded choices, the release boundary, architecture, contracts, C01-C15, F1-F5,
acceptance criteria and exclusions. Verified the draft against its SHA-256 below before marking the
specification approved. Only review status and handoff text changed after approval. The decision
covers software requirements, with C07 and physical milestones deferred. It grants no authority for
product implementation or external actions.

Draft 1 SHA-256 `6212032269f5265b5597d7b6754f389aa13afb64a6934e2edd8bd9d4abea003f`. Proposed draft 2
SHA-256 `9b023456afb066d4f8360265deea202ee4460eb0eb5a8ff731353b194bd3bc85`. Draft 3 SHA-256
`083b31ed34276c0c1bacadd5ad59797ca4e285393c177ed05abb4d2e79a93c46`. Draft 4 SHA-256
`a340d73a2f515c26f30d001dc2d9e3ff77f358702ec771fc73d95d1d585937b8`. Draft 5 SHA-256
`bec53f23c2c9405247aee7067643f267d30880cd9a3ce729daa5def67cbd38a5`. Draft 6 SHA-256
`3368303a28fa8a557c8f60e8a189fbc4e619db7ad77fba83958f53d55b2be37c`. Draft 7 SHA-256
`5bd703c386de56a0812cfb37c14e1141c41cb843b58dd70746a6ae595e8ce314`. Draft 8 SHA-256
`be04f698a80bacecbe8209a2e7775462453f39e4deddcc410fb798feebb3fbbc`. Draft 9 SHA-256
`694d98aaf8f4ecc6d39ad5a3d45af03e98e68ac01dd676871ebf14317eda9962`. Draft 10 SHA-256
`182f95851d02f7919d88161cf4719833ca79fba9815a16e1996bbcd965a5b5e3`. Local evidence under
`$DATA_DIR/spec-audit/0001/` includes `owner.md`, the formatter-only `base.md`, `proposal.diff`
against that baseline, `option-a.diff` against draft 2, `option-b.diff` against draft 3,
`workload.diff` against draft 4, `delivery-targets.diff` against draft 5, `device-minimum.diff`
against draft 6, `programmes.diff` against draft 7, `partner-exchange.diff` against draft 8,
`engine-coupling.diff` against draft 9 and `arithmetic.txt`.

- F1 independently gives A 45, B 35, overlap 20 and union 60 min. Four 5 s switches cost 20 s.
- F2 gives 12 bursts, 76,800 payload bytes and 720 available slots. At 61 devices 720/732 is 98.36%.
  Doubling the rate gives 120 slots per burst, enough for 100.
- F3 gives 1,140 timely, 30 late, 30 missing and 12 extra events. The last 60 IDs in the truncated
  control could still meet their deadlines.
- F4 has a 1 ms serialisation plus 2 ms propagation control. Actual topology, contact and trace
  feasibility remain unverified. For an illustrative 1,000-bit packet at 1,000,000 bit/s and a 1 us
  tick, the expected waits are 0 and 1,000 ticks. A second start at tick 1,001 is within tolerance
  and 1,002 fails when the first starts at zero.
- F5 gives 900, 700, 1,200 and 1,160 timely. At 23 s, 800 + 4 x 97 = 1,188. At 24 s the count falls
  to 1,184.

### Repository verification

- The initial `make plan-task TASK=create-or-audit-spec` needed the missing environment. After
  `make bootstrap`, the task brief, `make doctor`, `make run` and `make plan-status` passed. The
  starter still reports `agent-python-project 0.1.0 (agent_py)`.
- `make lint-md`, `make lint-doc-links`, `make lint-spec-plan`, `make ci` and `make ci-task` passed.
  The broad run passed 301 tests. `make quality` passed with 98.98% coverage and built the starter
  wheel and source archive. Bootstrap and the build needed writable uv cache access on retry.
- `git diff --check` passed. Checked `git status --short`, exact registry table equality against
  HEAD and draft 1, original contract, ASCII, all example pairs and patch
  reproduction. No service, heavy or release gate applies to this documentation review.

## Task review

Design only. The independent code task review does not apply. No implementation, scientific trial,
live acquisition or group audit was performed.

## Handoff

`make plan-status` confirmed the transition from two human tasks to one, with zero agent tasks
before and after. The next eligible task is `personalize-template-project` (HUMAN-GATED). Verified
that its original text is intact apart from the removed prerequisite. The approved specification
with the acceptance notice has SHA-256
`b41dbe1904eb7acf44e89c4013fab88588b073ad136f6e7fb2032aece98285bb`.

Removed `create-or-audit-spec` and its downstream `Requires` entry. The remaining `project-identity`
task owns personalisation, planning and the setup group audit. The three registry rows are
unchanged. C01-C15 remain in the design only.

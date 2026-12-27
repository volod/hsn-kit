# Decision support architecture

This page describes how HSN Kit turns orbit, packet and workload results into the planner's
decision. The product promises and acceptance controls are in the [specification](spec.md):
[F6](spec.md#f6---computed-contacts-drive-the-decision), the [reference run](spec.md#reference-run),
[C10](spec.md#c10---satellite-iot-infrastructure-sizing),
[C06](spec.md#c06---visualisation-and-export), [C16](spec.md#when-measurements-arrive) and the
[product decision gate](spec.md#product-decision-gate). When this page and the specification differ,
the specification wins.

## Direction

The orbit engines are only worth their cost if they change what a planner decides. A planner loads
two constellation snapshots, a site list and a workload. In one sitting the planner sees per-device
delivery verdicts for each option from computed contacts, the parameter values that flip them and
why each observation was missed. The planner also sees what the extra coverage costs per timely
observation and a measurement request for the assumption that matters most. A second planner
reproduces the result offline. The product also detects when it is not earning its keep, through
stop rules S1-S4.

## Components

```
  frozen orbits --(C02 Orekit, C08 Brahe)--> contacts.parquet --+
  F6 closed-form windows (engine-free, frozen manifest) --------+--> C04 policy --> C10 evaluator
                                                                                      |
  workload ledger (F2 keys, generator, seed) ---------------------------------------->+
                                                                                      |
          +----------------------+---------------------+------------------------------+
          |                      |                     |
   tipping-point search    run difference        cost comparison
   (verdict per tested     (changed hashes,      (gain bounds from C14
    value, brackets,        counts, cause per     T and U, cost per
    no_transition)          changed observation)  additional timely observation)
          |                      |                     |
          +----------+-----------+---------------------+
                     |
          C06 evidence view (diff and sweep panels)      C10 measurement priority
                                                                  |
  hsn-kit reference --> frozen fixture manifests                  v
     (F1-F6, worst status, exit code)                 C16 draft test plan (no authority)

  product decision gate = manual baseline + reference evaluation + planner result + gate record
```

- The tipping-point search, run difference and cost comparison are separate components, each with
  its own versioned report schema. They share the C10 evaluator, the observation ledger and the C14
  bound rule. None of them recomputes queue behaviour on its own.
- Geometry, policy and workload hashes are separate, so a sweep over a policy or workload parameter
  reuses computed geometry. A sweep over a geometry parameter repeats engine runs and is preflighted
  as a whole before any value starts.
- The reference command reads manifests frozen by the reference profiles and is delivered by release
  verification, because it needs every evaluator.
- The C06 panels read stored results through the generated API client. The browser never derives a
  verdict, count or cause from displayed samples.
- The decision gate adds no code path. It is a recorded procedure over the same reports.

## Data flows

**Computed contacts to verdicts.** Engines produce contact windows. C04 applies the terminal policy.
C10 replays the workload ledger through the FIFO link and scores aggregate, device and combined
verdicts with the C14 bounds. Device-verdict changes count as tipping points. When two engines agree
within tolerance but disagree on any verdict level, the verdict is `indeterminate` with reason
`model_sensitivity`.

**Tipping-point search.** Tested values are validated before scheduling: the list must be non-empty,
distinct and correctly typed, and numeric values are ordered. Each value is evaluated with the same
generator and seed. The report lists every change point. A failed or incomplete value is `not_run`
and splits a bracket. A clean range without a change is `no_transition` with its range and step. A
sweep is a parent record with one child run per tested value. Each child is an ordinary run with its
own revision, manifest, retry and replay. The worker publishes the sweep report only after every
child is terminal.

**Run difference.** Two runs that share observation keys are compared. Changed input hashes, changed
counts per stage and each changed observation are listed. Each miss gets one primary cause from an
ordered rule list. `switch_delay` requires a deterministic rerun with the link ready at the switch
request to save the observation. Runs with different keys are refused.

**Cost comparison.** An optional cost profile supplies costs, unit, baseline and period. Gain bounds
come from the definite and possible timely counts. A missing input, a period mismatch or a
non-positive lower gain withholds the figure with a named reason. No recommendation is made.

## Failure outcomes

| Component | Failure | Outcome |
| --- | --- | --- |
| F6 contacts | An engine cannot represent the frame | `unsupported`; the release row stays open |
| F6 contacts | Out of tolerance, or setup margin under 30 s | Fixture or setup fails |
| Verdicts | In-tolerance engine flip at any verdict level | `indeterminate`, `model_sensitivity`, affected levels and devices listed |
| Tipping-point search | Invalid list, failed value, over budget, no change | Rejected before scheduling; `not_run`; rejected before allocation; `no_transition` |
| Run difference | Different observation keys | Refused with the key difference |
| Cost comparison | Missing cost, period mismatch, no gain | `withheld` with the first applicable reason |
| Reference command | Engine absent, fail or indeterminate | Worst status reported; nonzero exit unless `pass` |
| Decision gate | No case, no analyst, no range, sparse sweep | S3 applies; an engineering reviewer runs the baseline; S2 stays open |

## Execution and storage

- A sweep is a parent record with one child run per tested value. The worker publishes the sweep
  report only after every child run is terminal. Cancelling the sweep cancels queued children.
- Run differences, sweep reports and cost reports are stored derived evaluations under
  `$DATA_DIR/<method>/<id>/`. Each has its own input digest and a manifest naming its source run
  manifests and the evaluator version, so it can be exported and replayed like a run.
- Reads and exports check current authority on every source run. A source run that is no longer
  permitted makes the derived report unavailable.
- Sweeps enter through `hsn-kit sweep` or `POST /v1/sweeps`. Run differences and cost reports enter
  through `hsn-kit compare` or `POST /v1/evaluations`. Both follow the run submission rules for 202,
  409, 422 and idempotency.
- A run referenced by a stored derived report keeps its record and non-protected files until every
  such report is deleted. Mandatory expiry still removes protected material and makes dependent
  reports unavailable.
- Derived evaluations are jobs under the run lifecycle. Sweep aggregation is enqueued idempotently
  on each child's terminal commit and by a worker startup scan, so a crash cannot leave a sweep
  without its report.
- Sweep reports take their digest from child revisions, outcomes and cancellation, so an
  all-cancelled sweep is still identifiable. A derived report is awaited, published, failed or
  deleted, and the startup scan requeues only awaited reports.
- Every read, cached read and export checks current authority on every input, including the cost
  profile. Cost comparisons require identical eligible ledgers, deadlines and scoring rules.
- Sweeps can be cancelled and stored reports deleted through the CLI and API. Derived evaluations
  are preflighted for replay count and storage, and cause replays run once per switch event.

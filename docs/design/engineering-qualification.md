# Engineering qualification architecture

This page describes the architecture of the engineering qualification extension. The product
promises, examples and acceptance controls are in
[C16](spec.md#c16---engineering-qualification-and-production-readiness). When the two differ, the
specification wins.

## Problem and decision

Programme managers need to know which tests a design change invalidates before they book a trial or
accept a pilot lot. Manual checklists leave retest selection to each team, and the reasoning is lost
when a supplier or partner changes.

HSN Kit uses one versioned qualification record for four engineering workstreams. Programme
ownership is configuration, not code. The extension is a separate group after the approved first
release and adds no prerequisite to it. Factory automation, live equipment control and physical
release decisions stay outside the software because they need partner interfaces and authority that
the product does not have.

## Workflow

1. Freeze the reference build, the candidate build, operating conditions, evidence rights, limits
   and test dependencies.
2. Compare matched trials and separate unmatched trials and confounders.
3. Trace each changed input through components, interfaces and requirements to dependent checks,
   then to affected units and lots.
4. Explain each retest and flag missing mappings for review.
5. The responsible reviewer explicitly accepts any proposed evidence reuse. Only an authorised
   engineering or quality lead records a decision on a specific report digest and scope. Physical
   release needs a separate decision.

Replacing a partner creates a new profile binding and never transfers approval, credentials or data permissions.

## Profiles

The four profiles are reusable across programmes. A programme can use several profiles and a profile
can serve several programmes.

| Profile | Workstream | Comparison it makes |
| --- | --- | --- |
| A | Mobile multi-constellation terminal | Each service alone and both switching directions on the same journey. |
| B | Local production of an existing geostationary (GEO) satellite terminal | A locally assembled terminal against its authorised reference design. First-pass yield is reported separately from acceptance after rework. |
| C | Stability of a moving terminal | The same route replayed against two builds. The longest interruption is reported even when average availability improves. |
| D | Affordable timing and positioning module | Two host interfaces against independent truth. The normal synchronisation input is lost and recovered while the independent calibrated reference keeps running. Power, cost and pilot yield are reported. |

## Components

```
  build records ----+                        +--> qualification report (JSON + per-check CSV)
  test plans -------+--> revision and run ---+          |
  trial records ----+    model (frozen,      |          v
  (permitted files)      content-addressed)  +--> disposition (role, digest, scope, expiry)
                              |
                              v
                     change-impact graph:
                     change -> component -> subassembly -> interface -> requirement -> check
                              |
                              v
                     retest | review | reuse-candidate   (per check, with the path shown)
```

- The extension reuses the [scenario and run contract](spec.md#scenario-and-run-contract), the
  [evidence contracts](spec.md#evidence-contracts) and
  [adapter conformance](spec.md#c15---open-adapter-conformance). It adds no transport, store or
  engine.
- Build records, test plans, trial records, reports and dispositions are versioned exchange schemas
  under `contracts/` with Python validation in `src/hsn_kit/contracts/`, as for every other exchange
  file.
- Partners, service networks, equipment and hosts are opaque IDs bound to immutable profile
  revisions. Names and private mappings stay in access-controlled configuration.
- The CLI and HTTP API return the same report for the same request. A second engineer can replay an
  evaluation offline from a permitted bundle.

## Retest selection rules

- A known dependency requires a retest. Missing lineage, a cycle, an unclassified change,
  incompatible controls or expired evidence requires review across the uncertain scope.
- Known retests stay in the result even when another path is uncertain.
- Only an unchanged check with valid, in-scope evidence can be proposed for reuse, and only the
  responsible reviewer can accept it.
- Absolute limits and relative regression limits are scored separately. Changing a limit creates a
  new evaluation and preserves the earlier one.
- A later field incident reopens the affected scope for review without reversing a recorded decision.

Supplier and partner changes are where a general workflow matters most. The design preserves the old
result and makes the team justify exactly what still applies to the new build.

## Measurements and model predictions

A prediction that needs physical validation is frozen in a test plan before any observation is
inspected. A C10 tipping-point result can export a draft test-plan entry. The draft has no authority
until the test lead edits, freezes and approves it. When permitted measurements arrive, a linked
evaluation with its own input digest reports separate verdicts for model agreement and the product
requirement. The rules are in [When measurements arrive](spec.md#when-measurements-arrive).

## Validation pilot

A paper pilot checks the workflow before tooling is built. It uses only synthetic data and does not
set the schedule.

- Two engineers receive a synthetic change from component X to component Y on units 03 and 04. Only
  the thermal test depends on that component. The enclosure inspection is independent and has
  current evidence.
- Each engineer traces the change on paper and then checks an independently prepared retest report.
- Success: both identify units 03 and 04 and only the thermal retest. With the dependency map
  removed, both withhold clearance.
- Record preparation time for later comparison with the tool. No time saving is claimed until the
  [C16 evaluation](spec.md#evaluation-and-limits) measures one.

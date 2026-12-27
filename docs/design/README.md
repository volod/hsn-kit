# Design

Begin with [the spec worksheet and review prompts](../guide/project-start.md#approve-the-spec).
Use the [worked example](../guide/plan-example.md) to trace an acceptance example into tasks.

The [product specification](spec.md) is the living source of truth for product behavior. It includes
the capability registry, the evaluation contract for each capability, explicit boundaries, and the
process for adding capabilities discovered during implementation.

Architecture documents explain how parts of the specification fit together. When they differ from
the specification, the specification wins.

- [Decision support architecture](decision-support.md) covers computed contacts, the C10 decision
  tools, the reference run and the product decision gate.
- [Engineering qualification architecture](engineering-qualification.md) covers the C16 workflow,
  profiles, retest selection and validation pilot.

The registry order is the implementation line followed by the
[forward plan](../impl/plan.md). `make lint-spec-plan` makes disagreement between those documents a
build failure.

Current behavior is indexed by [current implementation](../impl/current.md).

## Orbit reference vectors

The [Vallado reference cases](https://celestrak.org/publications/AIAA/2006-6753/) supply the
independent propagation checks for [C02](spec.md#c02---primary-orbital-calculations). The
publication host does not determine the acquisition adapter or the operator under test.

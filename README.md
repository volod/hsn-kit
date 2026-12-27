# HSN Kit

Hybrid Space Network Kit helps a planner decide how many sensors a satellite IoT service can
support, which observations reach a consumer by deadline and whether a second network is worth
the equipment. It combines orbit calculations, packet simulation and delivery sizing with
reproducible evidence. Today the package provides its identity and planning commands. Product
capabilities follow the [forward plan](docs/impl/plan.md).

## Quick start

Install Git, Make and uv, then run:

```bash
git clone https://github.com/volod/hsn-kit.git
cd hsn-kit
make bootstrap    # locked development environment
make run          # prints the installed identity
make plan-status  # next ready task in each lane
make ci           # required checks
```

`make help` lists every workflow.

## Documentation

| Document | Content |
| --- | --- |
| [Specification](docs/design/spec.md) | Product promises, capability registry and acceptance examples |
| [Decision support architecture](docs/design/decision-support.md) | Computed contacts, sweeps, run differences, cost reports and the decision gate |
| [Engineering qualification architecture](docs/design/engineering-qualification.md) | Retest selection, qualification profiles and validation pilot |
| [Forward plan](docs/impl/plan.md) | Remaining work in both lanes |
| [Current implementation](docs/impl/current.md) | Available behaviour and how to verify it |
| [Task records](docs/impl/records/README.md) | Task contracts, decisions and acceptance evidence |
| [Closed-research register](docs/impl/future-research.md) | Closed questions and what would reopen them |
| [Contributor rules](AGENTS.md) | Rules for every coding agent and contributor |
| [Learning path](docs/guide/learning-path.md) | Five steps for new maintainers |
| [Daily commands](docs/guide/commands.md) | Make targets and owner helpers |
| [Agent support](docs/guide/agent-support.md) | How each coding agent reads the shared rules |
| [Repository layout](docs/guide/layout.md) | Top-level directories and runtime output |
| [Development guide](docs/guide/development.md) | Environment, checks and test tiers |
| [Planning workflow](docs/guide/planning-workflow.md) | Task format, audits, ordering and completion |
| [Delivery guide](docs/guide/delivery.md) | Reviews, pull requests and group audits |
| [Project start](docs/guide/project-start.md) | From an idea to an approved spec and first plan |

## License

MIT. See [LICENSE](LICENSE).

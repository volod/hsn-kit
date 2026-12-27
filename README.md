# HSN Kit

Hybrid Space Network Kit - Satellite constellation calculations, network modelling, Satellite IoT,
PNT, and equipment integration

HSN Kit aims to help a planner decide how many sensors a satellite service can support and which
observations reach a consumer by deadline. The [approved specification](docs/design/spec.md)
describes the experiments. Today the package exposes
[identity and planning commands](docs/impl/current/product-core.md). Orbital calculations,
simulations and the browser workspace remain in the [forward plan](docs/impl/plan.md).

## Run from a checkout

Install Git, Make and uv. From a Linux shell run

```bash
git clone https://github.com/volod/hsn-kit.git
cd hsn-kit
make bootstrap
make doctor
make run
.venv/bin/hsn-kit-plan
```

`make run` calls `.venv/bin/hsn-kit info` and reports `hsn-kit 0.1.0 (hsn_kit)`. Import
`project_info` from `hsn_kit` for the same data in Python. The planner needs the checkout. Use
`make plan-status` to check both lanes and `make plan-task TASK=<id>` to read the next contract and
its prerequisites. Wait for explicit approval of the reviewed setup before starting product work.

## Learning path for maintainers

1. [Write a testable spec](docs/guide/project-start.md#approve-the-spec). Predict the result
   of a normal input and a counterexample before reading any code.
2. [Walk through a complete group](docs/guide/plan-example.md). Identify who supplies the
   sample, who makes the decision and what each approval unlocks.
3. [Review one task in a pull request](docs/guide/delivery.md#one-task-on-github). Compare
   the spec with the diff, test failures, command output and CI results.
4. [Plan a schema change](docs/guide/delivery.md#contracts-before-consumers). Decide what
   data and consumers to protect and rehearse recovery before release.
5. [Audit the whole group](docs/guide/delivery.md#independent-group-audits) with a different
   model or reasoning effort. Require evidence for both spec coverage and code quality.

Use the [practice exercises](docs/guide/delivery.md#learning-path-for-maintainers) to check
your understanding and choose improvements as the project grows.

## Daily commands

| Command | Purpose |
| --- | --- |
| `make help` | List supported workflows |
| `make bootstrap` | Create or update the locked development environment with Python 3.12, or with `PYTHON_VERSION=3.13` |
| `make run` | Show the installed HSN Kit identity |
| `make test` | Run the unit test suite |
| `make coverage` | Run tests with the coverage gate |
| `make format` | Apply Ruff formatting and format changed Markdown |
| `make format-md` | Rewrap long paragraphs in the Markdown files that differ from the last commit |
| `make ci` | Run required local and CI checks |
| `make ci-task` | Run affected checks and static rules, widening for shared or unknown impact |
| `make ci-full` | Run CI and every test that is not heavy, and record the pass |
| `make ci-release` | For group audits and releases: the group gate or its recorded pass, heavy tests and disposable adapters |
| `make quality` | Run CI checks, coverage, and package build |
| `make plan-status` | Count tasks, show lane priorities, and print a session prompt for each ready lane |
| `make plan-task TASK=<id>` | Print one open task with its rules, dependencies, and specification section |
| `make plan-prompt LANE=agent` | Print only the session prompt for the next agent or human task |
| `make gitnew <slug>` | Owner helper: update the default branch, delete merged branches and start the next numbered branch |
| `make agent` | Owner helper: start an agent session on the next plan task (`A=codex`, `L=human`) |
| `make review` | Owner helper: map the branch changes, task records and plan tasks for review |
| `make trace <term>` / `make ask "<question>"` | Owner helpers: find where something appears, or ask a read-only agent with cited evidence |
| `make gitct "<task name>"` | Owner helper: commit the whole tree as `<PREFIX> \| implemented <task name>`, push after confirmation and print the pull request link |
| `make plan-diff` | List plan tasks removed, added and changed since the branch left `main` |
| `make lint-spec-plan` | Check the capability registry, plan, closed-research register and records index |
| `make lint-doc-links` | Check relative Markdown files, anchors and code fences |
| `make quality-report` | Report files over the soft size limit |

Use Make targets for repeatable workflows. Direct `uv` debugging should first source
`scripts/shared/common.sh` and run `apy_load_env` so cache and link behavior follows `.env`.

## Documentation model

| What you need | Where to look |
| --- | --- |
| Product intent, capability boundaries, and evaluation | [Specification](docs/design/spec.md) |
| Remaining work, ordered by capability | [Forward plan](docs/impl/plan.md) |
| Available behavior and how to verify it | [Current implementation](docs/impl/current.md) |
| Original task contracts, decisions, and acceptance evidence | [Task records](docs/impl/records/README.md) |
| Research questions already closed, and what would reopen them | [Closed-research register](docs/impl/future-research.md) |

Define new capabilities and their evaluation in the specification before adding plan tasks.
For planned work, check the prerequisites and open a record with the original task before editing.
At acceptance, capture the check results and before and after plan counts in that record, update
the owning current-state page, and remove the accepted task from the forward plan. Update the
capability registry and any dependent tasks as needed. [Planning workflow](docs/guide/planning-workflow.md)

## Agent support

Keep shared rules for starting work, editing code, and verifying changes in
[AGENTS.md](AGENTS.md). Codex and Cursor read it directly. For other tools, supply that file
explicitly if necessary and ask the agent to summarize the rules before editing.

Claude Code imports the root policy, and Gemini's entry file directs contributors to it.
Keep these files focused on their integration. [CLAUDE.md](CLAUDE.md), [GEMINI.md](GEMINI.md),
[Agent integration details](docs/guide/development.md#agent-instructions)

## Layout

```text
src/hsn_kit/              production package
tests/                     unit and governance tests
docs/design/               product specification
docs/impl/plan.md          forward-only work
docs/impl/current/         delivered behavior
docs/impl/records/         task contracts and acceptance evidence
docs/guide/                contributor workflows
scripts/shared/            shared shell environment helpers
make/                      Make target groups included by the Makefile
.github/workflows/         required CI
```

Runtime output belongs under `$DATA_DIR/<method>/<run-id>/`, which defaults to `.data/` and is
ignored by Git.

## License

MIT. See [LICENSE](LICENSE).

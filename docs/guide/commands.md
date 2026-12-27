# Daily commands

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
| `make ci-task` | Run affected checks and static rules, with every unit test and named service case for shared or unknown impact |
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

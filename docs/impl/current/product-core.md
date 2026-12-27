# HSN Kit package and commands

The [HSN Kit repository](https://github.com/volod/hsn-kit) installs the Python distribution
`hsn-kit`. The current interface reports project identity and reads the implementation plan. The
[product workflows](../../design/spec.md#proposed-first-release) are planned.

## Check an installation

From a checkout with Git, Make and uv, run the [locked setup](../../guide/development.md#setup).

```bash
make bootstrap
make doctor
.venv/bin/python -c 'from hsn_kit import project_info; print(project_info())'
.venv/bin/hsn-kit info
.venv/bin/hsn-kit-plan
```

- `src/hsn_kit/metadata.py` defines the frozen `ProjectInfo` returned by `hsn_kit.project_info()`.
  The distribution and package names are `hsn-kit` and `hsn_kit`. A source checkout without
  installed metadata reports `0.0.0+uninstalled`.
- `src/hsn_kit/cli.py` parses `hsn-kit info`. The command and `make run` log
  `hsn-kit 0.1.0 (hsn_kit)` to standard error and exit zero. A missing command prints usage and
  exits 2.
- `src/hsn_kit/quality/plan_summary.py` reads the checked-out plan and registry. Run inside the
  repository or pass `--root` before the subcommand. The summary logs lane priorities.
  `hsn-kit-plan task ID` writes a brief to standard output or names the missing task and exits 1.
  See [plan checks](../../guide/development.md#documentation-checks) for prompts, diffs and
  validation.

## Verify packaging

`make test` covers the public import, fallback, command failures, installed entry points and
dependency isolation in `tests/test_metadata.py`, `tests/test_cli.py` and
`tests/test_installed_commands.py`. The `py.typed` marker lets strict mypy consumers see
`ProjectInfo` outside the checkout. Run `make build` and inspect the matching
`dist/hsn_kit-0.1.0.tar.gz` and `dist/hsn_kit-0.1.0-py3-none-any.whl`. Install the wheel with
runtime dependencies in a clean environment and repeat the checks from outside the source tree,
pointing the planner at the checkout. A checkout alone can mask missing files in a distribution.

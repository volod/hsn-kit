# Repository layout

```text
src/hsn_kit/              production package
tests/                     unit and governance tests
docs/design/               product specification and architecture documents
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

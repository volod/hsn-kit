# Locked environment, installed package identity, and distributions.
##@ Environment

.PHONY: bootstrap venv lock doctor run build

bootstrap: ## Create/update .venv from uv.lock with development tools
	@command -v uv >/dev/null 2>&1 || { echo "ERROR: uv is required"; exit 1; }
	@$(WITH_ENV) uv sync --locked --extra dev --python "$(PYTHON_VERSION)"

venv: bootstrap ## Alias for bootstrap

lock: ## Refresh uv.lock after dependency changes
	@$(WITH_ENV) uv lock

doctor: ## Verify required tools, files, and the installed package
	@command -v git >/dev/null
	@command -v uv >/dev/null
	@command -v make >/dev/null
	@test -f pyproject.toml -a -f uv.lock -a -f AGENTS.md
	@$(REQUIRE_VENV)
	@"$(PY)" -c 'import hsn_kit; print(hsn_kit.project_info().distribution)'

run: ## Show the installed HSN Kit identity
	@test -x "$(VENV)/bin/hsn-kit" || { echo "ERROR: run 'make bootstrap' first"; exit 1; }
	@"$(VENV)/bin/hsn-kit" info

build: ## Build source and wheel distributions
	@$(WITH_ENV) uv build

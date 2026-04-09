GIT_ROOT ?= $(shell git rev-parse --show-toplevel)

help: ## Show all Makefile targets.
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[33m%-30s\033[0m %s\n", $$1, $$2}'

format: ## Run code autoformatters (black).
	pre-commit install
	git ls-files | xargs pre-commit run black --files

lint: ## Run linters: pre-commit (black, ruff, codespell) and mypy.
	pre-commit install && git ls-files | xargs pre-commit run --show-diff-on-failure --files

test: ## Run tests via pytest.
	pytest tests --cov=llama_index --cov-report=term-missing

install: ## Install the package in dev mode.
	uv pip install -e .

install-dev: ## Install with dev dependencies.
	uv pip install -e ".[dev]"

build: ## Build the package.
	uv build

publish: ## Publish to PyPI.
	uv publish

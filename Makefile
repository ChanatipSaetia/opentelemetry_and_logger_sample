include .env
export
run-command:
	uv run opentelemetry-instrument \
    --service_name "LOGGER-TRY" \
	python -m src.logger.main


init:
	@echo "Initializing project..."
	uv venv
	uv sync
	uv run opentelemetry-bootstrap -a requirements | uv pip install --requirement -


check:
	uv run ruff check --fix
	uv run ruff format
	uv run ty check

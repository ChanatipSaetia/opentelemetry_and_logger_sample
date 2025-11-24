# Copilot Instructions for AI Agents

## Project Overview
- This project is a Python codebase focused on logging and telemetry, with main logic in `src/logger/`.
- Key modules: `logger.py`, `meter.py`, `main.py`, and `submain.py`.
- The structure suggests modular logging/telemetry utilities, likely for use in larger applications or as a library.

## Architecture & Patterns
- All core logic is under `src/logger/`. Each file appears to encapsulate a distinct concern (e.g., logging, metering, main entry points).
- Use relative imports within the `logger` package.
- Log files or outputs may be stored in the top-level `log/` directory.
- No web server or API layer is present; this is a backend utility/library project.

## Developer Workflows
- **Build/Run:**
  - Use `python -m src.logger.main` or `python -m src.logger.submain` to run main entry points.
  - The `Makefile` may contain shortcuts for common tasks (review it for details).
- **Testing:**
  - No explicit test directory or files found; add tests under `tests/` if needed.
- **Debugging:**
  - Use standard Python debugging tools (e.g., `pdb`).

## Conventions
- All source code is in `src/logger/`.
- Use snake_case for file and function names.
- Keep logging and telemetry logic modular and separated by concern.
- Store persistent logs in the `log/` directory.

## Integration & Dependencies
- Project dependencies are managed via `pyproject.toml`.
- Use `docker-compose.yml` for containerized workflows if needed.
- No external service integrations are hardcoded; check `pyproject.toml` for dependencies.

## Examples
- To run the main logger: `python -m src.logger.main`
- To run the meter: `python -m src.logger.meter`

## Key Files
- `src/logger/logger.py`: Core logging logic
- `src/logger/meter.py`: Telemetry/metering logic
- `src/logger/main.py`, `src/logger/submain.py`: Entry points
- `pyproject.toml`: Dependency management
- `Makefile`: Developer workflow shortcuts
- `docker-compose.yml`: Container orchestration

---

For more details, review the source files in `src/logger/` and the `Makefile` for workflow automation.

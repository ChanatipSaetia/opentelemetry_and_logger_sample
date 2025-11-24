# OpenTelemetry Logger & Meter Utilities

This project provides modular Python utilities for logging and telemetry, designed for easy integration into larger applications or as a standalone library.

## Project Structure

- All core logic is under `src/logger/`:
	- `logger.py`: Core logging logic
	- `meter.py`: metering logic
	- `main.py`: Entry points for running the logger
- Persistent logs are stored in the top-level `log/` directory.
- Project dependencies are managed via `pyproject.toml`.
- Developer workflow shortcuts are in the `Makefile`.
- Container orchestration (if needed) via `docker-compose.yml`.

## Usage

Run the main logger:

```bash
python -m src.logger.main
```

## Development

- Use relative imports within the `logger` package.
- Use snake_case for file and function names.
- Keep logging and telemetry logic modular and separated by concern.
- Add tests under a `tests/` directory if needed (not present by default).
- Use standard Python debugging tools (e.g., `pdb`).

### Build & Run

- The `Makefile` may contain shortcuts for common tasks. Review it for details.
- For containerized workflows, use `docker-compose.yml`.

## Contributing

Contributions are welcome! Please follow the existing code style and structure. Add new modules under `src/logger/` and update documentation as needed.

---


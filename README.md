# codingtest

[![CI](https://github.com/sumoward/codingtest/actions/workflows/ci.yml/badge.svg)](https://github.com/sumoward/codingtest/actions/workflows/ci.yml)

A small, fully tested Flask service to use as the starting point for a coding
test. It gives a candidate (or you) a working, typed, linted and containerised
web service, so the time goes into the exercise instead of the setup.

## What you get

- An application factory (`codingtest.create_app`) with a blueprint, JSON
  error responses and security headers on every response.
- Configuration from `CODINGTEST_*` environment variables.
- A `codingtest` command for local development and a gunicorn-based
  Docker image for production.
- Unit tests and an end-to-end test over a real socket, with a 95% coverage gate.
- Ruff (lint, format, import sorting, bandit security rules), strict mypy,
  pre-commit hooks, `pip-audit`, Dependabot and GitHub Actions CI.

## Endpoints

| Method | Path      | Response                                                        |
| ------ | --------- | --------------------------------------------------------------- |
| GET    | `/`       | `{"name": "codingtest", "version": "2.0.0", "endpoints": [...]}` |
| GET    | `/health` | `{"status": "ok"}` (never cached)                               |

Any other path or method returns a JSON error, for example
`{"error": "Not Found", "message": "...", "status": 404}`.

## Quick start

Requires Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pip install -e . --no-deps
pre-commit install

codingtest                # or: python -m codingtest
curl http://127.0.0.1:5000/health
```

`codingtest --help` lists the options (`--host`, `--port`, `--debug`). The
server binds to `127.0.0.1` by default; only use `--debug` on your own
machine, because the Flask debugger can execute code.

## Configuration

Every Flask setting can be set with an environment variable prefixed with
`CODINGTEST_`. Values are parsed as JSON when possible.

| Variable                         | Default      | Purpose                                  |
| -------------------------------- | ------------ | ---------------------------------------- |
| `CODINGTEST_SERVICE_NAME`        | `codingtest` | Name reported by `/`                     |
| `CODINGTEST_MAX_CONTENT_LENGTH`  | `1048576`    | Largest accepted request body, in bytes  |

Tests can also pass settings directly: `create_app({"TESTING": True})`.

## Development

```bash
pytest -n auto --cov      # tests in parallel, with coverage
ruff check . && ruff format --check .
mypy
pre-commit run --all-files
pip-audit -r requirements-dev.txt
python -m build           # sdist and wheel in dist/
```

### Dependencies

Dependencies are declared in `pyproject.toml` and pinned in two lock files:

- `requirements.txt`: runtime and gunicorn, used by the Docker image.
- `requirements-dev.txt`: everything above plus the development tools.

After changing `pyproject.toml`, regenerate both with
[uv](https://docs.astral.sh/uv/):

```bash
uv pip compile pyproject.toml --extra prod --universal --python-version 3.11 -o requirements.txt
uv pip compile pyproject.toml --extra prod --extra dev --universal --python-version 3.11 -o requirements-dev.txt
```

Dependabot opens a monthly PR to keep these, the GitHub Actions and the base
image up to date.

## Running in production

```bash
docker build -t codingtest .
docker run --rm -p 8000:8000 codingtest
```

The image runs gunicorn as a non-root user and has a health check on
`/health`. Without Docker: `pip install .[prod]` then
`gunicorn --bind 0.0.0.0:8000 "codingtest:create_app()"`.

## Project layout

```text
codingtest/
  __init__.py     package exports and version
  __main__.py     the `codingtest` command
  app.py          application factory, routes, error handling, headers
tests/
  conftest.py     app, client and live-server fixtures
  test_app.py     endpoint, header and configuration tests
  test_main.py    command line tests
```

## Adding an exercise

1. Add a route to the `api` blueprint in `codingtest/app.py` (or a new
   blueprint module registered in `create_app`).
2. Add tests under `tests/` named `test_*.py`.
3. Run `pre-commit run --all-files` and `pytest --cov` before committing.

## License

[MIT](LICENSE)

## Documentation

- [Wiki](https://github.com/sumoward/codingtest/wiki) — project notes and AI lessons learned. In-repo seed pages are under [`wiki/`](wiki/Home.md) until published to the GitHub wiki.
- [Contributing](CONTRIBUTING.md)
- [Security](SECURITY.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- Licence: MIT — see [`LICENSE`](LICENSE).

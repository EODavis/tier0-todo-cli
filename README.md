# Tier 0 — Project 1: CLI Todo App

A minimal Python CLI todo app backed by SQLite. First rung of the Tier 0→5
build ladder: Bash → Python/Java CLIs → networked APIs → containers →
Kubernetes → production patterns.

[![CI](https://github.com/EODavis/tier0-todo-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/EODavis/tier0-todo-cli/actions/workflows/ci.yml)

## Stack
Python 3.12, stdlib `sqlite3`, `argparse`. No external deps for the app itself.

## Run it
```bash
python src/todo.py add "Buy milk"
python src/todo.py list
python src/todo.py done 1
python src/todo.py rm 1
```

## Run with Docker
```bash
docker build -t todo-cli .
docker run --rm todo-cli add "Buy milk"
```
Note: each `docker run` is a fresh container filesystem, so the SQLite file
won't persist between runs unless you mount a volume:
```bash
docker run --rm -v "$(pwd)/data:/app" todo-cli add "Buy milk"
```

## Test
```bash
pip install pytest ruff
pytest tests -v
ruff check src tests
```

## CI/CD
`.github/workflows/ci.yml` runs lint (ruff) + tests (pytest) on every push/PR
to `main`.

## Clone-and-run check
```bash
git clone <repo-url> && cd tier0-todo-cli
python -m venv venv && source venv/bin/activate
pip install pytest ruff
pytest tests -v
python src/todo.py add "It works"
python src/todo.py list
```

## Next step in the ladder
Tier 1: wrap this logic in a FastAPI HTTP layer, swap SQLite for Postgres,
put Nginx in front of it via docker-compose.

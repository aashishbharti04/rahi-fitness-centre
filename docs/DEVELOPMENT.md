# Development Setup Guide

This guide gets you from a fresh clone to a running, testable development environment.

## 1. Prerequisites

- **Python 3.9+** (`python --version`)
- **git**
- (Optional) a **MySQL** server if you want to develop against the MySQL backend

## 2. Clone & create a virtual environment

```bash
git clone https://github.com/aashishbharti04/rahi-fitness-centre.git
cd rahi-fitness-centre

python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate
```

## 3. Install in editable mode with dev tools

```bash
pip install -e ".[dev]"
```

This installs the package plus `pytest`, `pytest-cov` and `ruff`.

## 4. Configure

```bash
cp .env.example .env
```

The defaults use **SQLite**, so the app runs with no further setup. To target MySQL, set
`DB_BACKEND=mysql` and the `MYSQL_*` values, then `pip install ".[mysql]"`.

## 5. Run the app

```bash
fitness-centre
# or
python -m fitness_centre
```

## 6. Run the checks

```bash
# Lint
ruff check .

# Auto-format
ruff format .

# Tests (with coverage)
pytest --cov=fitness_centre --cov-report=term-missing
```

The test suite uses an **in-memory SQLite** database, so it needs no server and leaves no
files behind.

## 7. Project conventions

- **One change per branch/PR.** Branch names like `feature/...`, `fix/...`, `docs/...`.
- **Keep layers clean:** no SQL outside `repositories.py`/`database.py`; no `rich` outside
  `ui.py`; no business rules in `cli.py`.
- **Write tests** for new logic; keep the suite green and server-less.
- **Conventional commits** (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`).

## 8. Useful commands

| Task                         | Command                                   |
|------------------------------|-------------------------------------------|
| Run app                      | `fitness-centre`                          |
| Run tests                    | `pytest`                                   |
| Lint                         | `ruff check .`                            |
| Format                       | `ruff format .`                           |
| Build distribution           | `python -m build`                         |
| Fresh SQLite DB              | delete `fitness_centre.db`                |

## Troubleshooting

- **`No module named fitness_centre`** — you didn't install the package; run
  `pip install -e ".[dev]"`.
- **Garbled icons on Windows** — use Windows Terminal or run `chcp 65001`.
- **MySQL connection errors** — verify the server is running and your `.env` values are
  correct; the driver is installed via `pip install ".[mysql]"`.

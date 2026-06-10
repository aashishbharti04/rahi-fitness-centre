# Folder Structure

```
rahi-fitness-centre/
├── .github/                       # GitHub community & automation config
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md          # 🐛 Bug report form
│   │   ├── feature_request.md     # 💡 Feature request form
│   │   └── config.yml             # Issue chooser links
│   ├── workflows/
│   │   └── ci.yml                 # Lint → Test (3.9–3.12) → Build pipeline
│   └── PULL_REQUEST_TEMPLATE.md   # PR checklist
│
├── src/
│   └── fitness_centre/            # The application package (src layout)
│       ├── __init__.py            # Package metadata & version
│       ├── __main__.py            # `python -m fitness_centre` entry point
│       ├── cli.py                 # App controller: menus, routing, lifecycle
│       ├── ui.py                  # Presentation layer (rich) — banners, tables, footer
│       ├── services.py            # Business logic (Auth / Member / Equipment)
│       ├── repositories.py        # Data access — the only place with SQL
│       ├── database.py            # Connection mgmt + SQLite/MySQL abstraction + schema
│       ├── models.py              # Typed domain models (dataclasses)
│       ├── security.py            # PBKDF2 password hashing & verification
│       ├── validators.py          # Input validation helpers
│       ├── config.py              # Env-based settings (12-factor)
│       └── exceptions.py          # Domain-specific exception hierarchy
│
├── tests/                         # Pytest suite (in-memory SQLite, server-less)
│   ├── conftest.py                # Shared fixtures
│   ├── test_security.py           # Hashing & verification
│   ├── test_auth.py               # Register / login flows
│   ├── test_services.py           # Member & equipment logic
│   └── test_database.py           # Schema + injection-safety
│
├── docs/                          # Project documentation
│   ├── ARCHITECTURE.md            # Layered design & request flow
│   ├── FOLDER_STRUCTURE.md        # This file
│   ├── API.md                     # Data model & internal API reference
│   ├── DEVELOPMENT.md             # Local dev setup guide
│   ├── DEPLOYMENT.md              # Packaging & deployment guide
│   └── report/                    # Original academic report & presentation
│
├── assets/                        # Screenshots & images for the README
│
├── .env.example                   # Sample environment configuration
├── .gitignore
├── pyproject.toml                 # Packaging, dependencies, tool config (ruff/pytest)
├── requirements.txt               # Runtime dependencies
├── requirements-dev.txt           # Dev dependencies
├── README.md
├── LICENSE                        # MIT
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── CHANGELOG.md
```

## Why a `src/` layout?

Putting the package under `src/` (rather than the repo root) prevents accidental imports of
the un-installed package during testing, which catches packaging mistakes early. Tests run
against the *installed* code, exactly as users will experience it.

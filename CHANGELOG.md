# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-06-10

The first stable, open-source release — a complete rewrite of the original
single-file school project into a professional, tested package.

### Added
- Layered architecture: `config`, `database`, `models`, `repositories`, `services`,
  `security`, `validators`, `ui`, `cli`.
- **SQLite** backend (zero-config default) alongside the original **MySQL** backend,
  selectable via `DB_BACKEND`.
- **PBKDF2‑HMAC‑SHA256** salted password hashing (`security.py`).
- Environment-based configuration with `.env` support (`config.py`, `.env.example`).
- Rich-powered terminal UI: themed banner, menus, tables, spinners (loading states),
  empty/error states, and a professional footer with contact & social links.
- Input validation layer with friendly error messages.
- Full test suite (18 tests) running entirely on in-memory SQLite.
- Packaging via `pyproject.toml` with a `fitness-centre` console entry point.
- Complete open-source kit: README, LICENSE (MIT), CONTRIBUTING, CODE_OF_CONDUCT,
  SECURITY, CHANGELOG, issue/PR templates, and GitHub Actions CI.
- Architecture, folder-structure, API, development and deployment documentation.

### Changed
- Replaced string-concatenated SQL with **parameterised queries** everywhere.
- Replaced substring-matching login with proper hashed-credential verification.
- Normalised the schema and naming (`custmer`→`members`, `jim_items`→`equipment`, etc.).

### Security
- Removed hardcoded database credentials from source.
- Eliminated SQL-injection vectors.
- Stopped storing passwords in plaintext.

### Removed
- Legacy top-level scripts (`fitness_centre_main.py`, `main_tables.py`,
  `tables(ALL)/*`) and stray Office lock files.

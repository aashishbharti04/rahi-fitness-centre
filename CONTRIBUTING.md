# Contributing to RAHI Fitness Centre

First off — thank you for taking the time to contribute! 🎉 This guide explains how to
propose changes so they can be merged smoothly.

## Code of Conduct

This project and everyone participating in it is governed by our
[Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold it.

## Ways to Contribute

- 🐛 **Report bugs** — open a [bug report](.github/ISSUE_TEMPLATE/bug_report.md)
- 💡 **Suggest features** — open a [feature request](.github/ISSUE_TEMPLATE/feature_request.md)
- 📝 **Improve docs** — typos, clarifications and examples are all welcome
- 🔧 **Submit code** — see the workflow below

## Development Setup

```bash
git clone https://github.com/aashishbharti04/rahi-fitness-centre.git
cd rahi-fitness-centre
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) for a deeper tour.

## Development Workflow

1. **Fork** the repository and create a branch from `main`:
   ```bash
   git checkout -b feature/short-description
   ```
2. Make your change. Keep it focused — one logical change per PR.
3. **Add or update tests** for any behaviour you change.
4. **Run the checks** locally — they must all pass:
   ```bash
   ruff check .
   ruff format --check .
   pytest
   ```
5. **Commit** using clear, conventional messages:
   ```
   feat: add member search
   fix: handle empty amount in member form
   docs: clarify MySQL setup
   ```
6. **Push** and open a **Pull Request** using the template. Link any related issues.

## Coding Standards

- **Style:** [`ruff`](https://github.com/astral-sh/ruff) enforces lint + formatting (88‑col).
- **Architecture:** respect the layering — UI ↔ services ↔ repositories ↔ database.
  Never put SQL outside `repositories.py`/`database.py`, and never put `rich` outside `ui.py`.
- **Security:** all SQL must be parameterised; never log or print secrets.
- **Types:** add type hints to new functions; prefer dataclasses for data.
- **Tests:** new logic ships with tests; the suite must stay green and server-less.

## Reporting Security Issues

Please do **not** open public issues for vulnerabilities. Follow our
[Security Policy](SECURITY.md).

## Questions?

Open a [discussion](https://github.com/aashishbharti04/rahi-fitness-centre/discussions) or
reach out via the contacts in the [README](README.md). Happy contributing! 💪

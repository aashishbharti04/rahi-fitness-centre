<div align="center">

# 🏋️ RAHI Fitness Centre

### A professional, menu-driven CLI gym-management system

[![CI](https://github.com/aashishbharti04/rahi-fitness-centre/actions/workflows/ci.yml/badge.svg)](https://github.com/aashishbharti04/rahi-fitness-centre/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Code style: ruff](https://img.shields.io/badge/lint-ruff-orange.svg)](https://github.com/astral-sh/ruff)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Manage gym **members**, **equipment** and **user accounts** from a beautiful terminal UI —
backed by **SQLite** out of the box, or **MySQL** for production.

</div>

---

## 📖 Project Overview

RAHI Fitness Centre is a console application for running the day-to-day operations of a
gym. It began as a Class‑12 Python + MySQL school project and has been refactored into a
clean, tested, production-ready open-source codebase that follows industry best practices:
a layered architecture, parameterised queries, hashed passwords, environment-based
configuration and a rich, themed terminal interface.

> **Note:** This is a **terminal (CLI) application**, not a web app. The "UI/UX" goals
> (theming, loading states, empty/error states, responsive layout) are delivered through
> the [`rich`](https://github.com/Textualize/rich) library, which adapts automatically to
> your terminal's light/dark theme and width.

## ✨ Features

- 🔐 **Secure authentication** — sign up & log in with **PBKDF2‑SHA256** salted password hashing
- 👥 **Member management** — add and list gym members with their dues
- 🏋️ **Equipment management** — track equipment, purchase & service dates, and active users
- 🗄️ **Pluggable database** — **SQLite** (zero-config default) or **MySQL** (production)
- 🛡️ **Injection-proof** — every query is parameterised
- 🎨 **Premium terminal UI** — themed panels, tables, spinners (loading states), and friendly empty/error states
- 🌗 **Light/Dark aware** — colours adapt to your terminal theme automatically
- ⚙️ **12‑factor config** — all secrets read from the environment / `.env`
- ✅ **Fully tested** — fast, server-less test suite with CI

## 🖼️ Screenshots

> _Replace the placeholders below with real captures (`docs/` or `assets/`)._

| Main menu | Members table | Footer |
|-----------|---------------|--------|
| ![Main menu](assets/screenshot-menu.png) | ![Members](assets/screenshot-members.png) | ![Footer](assets/screenshot-footer.png) |

## 🚀 Installation

### Prerequisites
- Python **3.9+**
- (Optional) A MySQL server, only if you choose the MySQL backend

### Steps

```bash
# 1. Clone
git clone https://github.com/aashishbharti04/rahi-fitness-centre.git
cd rahi-fitness-centre

# 2. Create & activate a virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Install
pip install -e .            # runtime only
# or for development (tests + lint):
pip install -e ".[dev]"

# 4. Configure
cp .env.example .env        # then edit if needed (SQLite works with defaults)
```

## ▶️ Usage

```bash
# Run via the installed console script:
fitness-centre

# …or as a module:
python -m fitness_centre
```

You'll be greeted with the main menu:

```
┌──────────── Main Menu ────────────┐
│   1   Login                       │
│   2   Create a new account        │
│   3   Exit                        │
└───────────────────────────────────┘
```

Create an account, log in, and manage members & equipment from the dashboard.

## ⚙️ Configuration

All configuration is read from environment variables (optionally from a `.env` file).
See [`.env.example`](.env.example) for the full list.

| Variable         | Default               | Description                                   |
|------------------|-----------------------|-----------------------------------------------|
| `CENTRE_NAME`    | `RAHI Fitness Centre` | Name shown in the banner/footer               |
| `DB_BACKEND`     | `sqlite`              | `sqlite` or `mysql`                           |
| `SQLITE_PATH`    | `fitness_centre.db`   | SQLite file path (`:memory:` for ephemeral)   |
| `MYSQL_HOST`     | `localhost`           | MySQL host                                    |
| `MYSQL_PORT`     | `3306`                | MySQL port                                    |
| `MYSQL_USER`     | `root`                | MySQL user                                    |
| `MYSQL_PASSWORD` | _(empty)_             | MySQL password — **never hardcode this**      |
| `MYSQL_DATABASE` | `fit_project`         | MySQL database name                           |

### Using MySQL

```bash
pip install ".[mysql]"          # install the driver
# set DB_BACKEND=mysql and the MYSQL_* values in your .env, then:
fitness-centre
```

## 🚢 Deployment

This is a self-contained CLI, so "deployment" means distributing the package. See
[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) for details on building a wheel, running in
Docker, and pointing at a managed MySQL instance.

```bash
python -m build           # produces dist/*.whl and dist/*.tar.gz
pip install dist/*.whl
```

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our
[Code of Conduct](CODE_OF_CONDUCT.md) first. In short:

1. Fork & branch (`git checkout -b feature/my-feature`)
2. `pip install -e ".[dev]"`
3. Make changes, add tests
4. `ruff check . && pytest`
5. Open a Pull Request 🎉

## ❓ FAQ

<details>
<summary><b>Do I need MySQL to run this?</b></summary>

No. The default backend is **SQLite**, which is built into Python — nothing to install.
MySQL is optional and only used when `DB_BACKEND=mysql`.
</details>

<details>
<summary><b>Where are passwords stored?</b></summary>

Passwords are **never** stored in plaintext. They are hashed with salted
PBKDF2‑HMAC‑SHA256 (200k iterations) before being written to the database.
</details>

<details>
<summary><b>The icons look like boxes / question marks on Windows.</b></summary>

The app forces UTF‑8 output, but very old terminals may still struggle. Use Windows
Terminal or set the code page with `chcp 65001`.
</details>

<details>
<summary><b>How do I reset the database?</b></summary>

Delete the `fitness_centre.db` file (SQLite) or drop the tables in MySQL. Tables are
recreated automatically on next run.
</details>

## 📚 Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Folder Structure](docs/FOLDER_STRUCTURE.md)
- [Data Model / API](docs/API.md)
- [Development Setup](docs/DEVELOPMENT.md)
- [Deployment](docs/DEPLOYMENT.md)

## 📄 License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

<div align="center">

### 👤 Author & Contact

**Aashish Bharti** · 📧 [aashish@marketdoctorsonline.com](mailto:aashish@marketdoctorsonline.com)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://in.linkedin.com/in/aashana1012)
[![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)](https://github.com/aashishbharti04)
[![YouTube](https://img.shields.io/badge/YouTube-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@CodeWithAsur)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/asurwave1012)

© RAHI Fitness Centre. All rights reserved.

_This project is open source and available for educational, learning, and community contributions._

⭐ If you find this useful, consider giving it a star!

</div>

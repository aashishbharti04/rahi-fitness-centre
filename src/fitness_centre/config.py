"""Application configuration loaded from environment variables.

Secrets (database passwords, hosts) are **never** hardcoded. They are read
from the environment — optionally populated from a local ``.env`` file — so the
same code runs safely in development, CI and production.

Copy ``.env.example`` to ``.env`` and adjust the values to get started.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from .exceptions import ConfigError

# Load a local .env file if present. python-dotenv is optional at runtime; if it
# is not installed we silently fall back to the real process environment.
try:  # pragma: no cover - trivial import guard
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:  # pragma: no cover
    pass


def _get_bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    """Immutable, validated application settings.

    Attributes:
        backend: ``"sqlite"`` (default) or ``"mysql"``.
        sqlite_path: Filesystem path for the SQLite database file.
        mysql_host / mysql_port / mysql_user / mysql_password / mysql_database:
            Connection details used only when ``backend == "mysql"``.
        centre_name: Display name shown in the UI banner.
    """

    backend: str = "sqlite"
    sqlite_path: str = "fitness_centre.db"

    mysql_host: str = "localhost"
    mysql_port: int = 3306
    mysql_user: str = "root"
    mysql_password: str = ""
    mysql_database: str = "fit_project"

    centre_name: str = "RAHI Fitness Centre"

    @classmethod
    def from_env(cls) -> Settings:
        """Build settings from the process environment, validating as we go."""
        backend = os.getenv("DB_BACKEND", "sqlite").strip().lower()
        if backend not in {"sqlite", "mysql"}:
            raise ConfigError(
                f"Unsupported DB_BACKEND={backend!r}; expected 'sqlite' or 'mysql'."
            )

        try:
            port = int(os.getenv("MYSQL_PORT", "3306"))
        except ValueError as exc:
            raise ConfigError("MYSQL_PORT must be an integer.") from exc

        return cls(
            backend=backend,
            sqlite_path=os.getenv("SQLITE_PATH", "fitness_centre.db"),
            mysql_host=os.getenv("MYSQL_HOST", "localhost"),
            mysql_port=port,
            mysql_user=os.getenv("MYSQL_USER", "root"),
            mysql_password=os.getenv("MYSQL_PASSWORD", ""),
            mysql_database=os.getenv("MYSQL_DATABASE", "fit_project"),
            centre_name=os.getenv("CENTRE_NAME", "RAHI Fitness Centre"),
        )

    @property
    def is_sqlite(self) -> bool:
        return self.backend == "sqlite"

    @property
    def is_mysql(self) -> bool:
        return self.backend == "mysql"

    @property
    def resolved_sqlite_path(self) -> str:
        """Absolute SQLite path (``:memory:`` is passed through unchanged)."""
        if self.sqlite_path == ":memory:":
            return self.sqlite_path
        return str(Path(self.sqlite_path).expanduser().resolve())

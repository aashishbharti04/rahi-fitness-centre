"""Database access layer with a pluggable backend.

This module hides the difference between SQLite (default, zero-config — great
for development, tests and CI) and MySQL (the original project's backend, kept
for production parity). Both speak the same small interface, and **all** queries
are parameterised, which eliminates the SQL-injection vulnerabilities present in
the original scripts.
"""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from typing import Any

from .config import Settings
from .exceptions import DatabaseError, DuplicateRecordError

# Schema definitions, written in portable SQL. ``AUTOINCREMENT``/``AUTO_INCREMENT``
# differ between engines, so the id columns are created per-backend below.
_SQLITE_SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT    NOT NULL UNIQUE,
    password_hash TEXT    NOT NULL,
    full_name     TEXT    NOT NULL,
    created_at    TEXT    NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS members (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    name         TEXT    NOT NULL,
    address      TEXT    NOT NULL,
    joined_date  TEXT    NOT NULL,
    amount_paid  REAL    NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS equipment (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    name              TEXT    NOT NULL,
    purchase_date     TEXT    NOT NULL,
    last_service_date TEXT,
    active_users      INTEGER NOT NULL DEFAULT 0
);
"""

_MYSQL_SCHEMA = [
    """
    CREATE TABLE IF NOT EXISTS users (
        id            INT AUTO_INCREMENT PRIMARY KEY,
        username      VARCHAR(100) NOT NULL UNIQUE,
        password_hash VARCHAR(255) NOT NULL,
        full_name     VARCHAR(150) NOT NULL,
        created_at    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS members (
        id          INT AUTO_INCREMENT PRIMARY KEY,
        name        VARCHAR(150)  NOT NULL,
        address     VARCHAR(1000) NOT NULL,
        joined_date VARCHAR(50)   NOT NULL,
        amount_paid DECIMAL(10,2) NOT NULL DEFAULT 0
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS equipment (
        id                INT AUTO_INCREMENT PRIMARY KEY,
        name              VARCHAR(150) NOT NULL,
        purchase_date     VARCHAR(50)  NOT NULL,
        last_service_date VARCHAR(50),
        active_users      INT          NOT NULL DEFAULT 0
    )
    """,
]


class Database:
    """A thin, backend-agnostic wrapper around a DB-API connection.

    Use it as a context manager so connections are always closed::

        with Database(settings) as db:
            db.init_schema()
            rows = db.query("SELECT * FROM members")
    """

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._conn: Any = None

    # -- connection lifecycle -------------------------------------------------

    def connect(self) -> Database:
        """Open the underlying connection for the configured backend."""
        if self._conn is not None:
            return self
        try:
            if self._settings.is_sqlite:
                import sqlite3

                self._conn = sqlite3.connect(self._settings.resolved_sqlite_path)
                self._conn.row_factory = sqlite3.Row
                self._conn.execute("PRAGMA foreign_keys = ON")
            else:  # MySQL
                import mysql.connector as mysql

                self._conn = mysql.connect(
                    host=self._settings.mysql_host,
                    port=self._settings.mysql_port,
                    user=self._settings.mysql_user,
                    password=self._settings.mysql_password,
                    database=self._settings.mysql_database,
                )
        except ImportError as exc:  # pragma: no cover - depends on environment
            raise DatabaseError(
                "MySQL backend selected but 'mysql-connector-python' is not "
                "installed. Run: pip install mysql-connector-python"
            ) from exc
        except Exception as exc:  # noqa: BLE001 - re-wrapped as domain error
            raise DatabaseError(f"Could not connect to the database: {exc}") from exc
        return self

    def close(self) -> None:
        if self._conn is not None:
            self._conn.close()
            self._conn = None

    def __enter__(self) -> Database:
        return self.connect()

    def __exit__(self, *_exc: object) -> None:
        self.close()

    # -- helpers --------------------------------------------------------------

    @property
    def placeholder(self) -> str:
        """Parameter placeholder for the active backend (``?`` vs ``%s``)."""
        return "?" if self._settings.is_sqlite else "%s"

    def ph(self, sql: str) -> str:
        """Translate ``?`` placeholders to the backend's style.

        Queries are written with the SQLite ``?`` style for readability; this
        converts them to ``%s`` for MySQL when needed.
        """
        return sql if self._settings.is_sqlite else sql.replace("?", "%s")

    @contextmanager
    def _cursor(self) -> Iterator[Any]:
        if self._conn is None:
            self.connect()
        cursor = self._conn.cursor()
        try:
            yield cursor
        finally:
            cursor.close()

    # -- schema ---------------------------------------------------------------

    def init_schema(self) -> None:
        """Create tables if they do not already exist (idempotent)."""
        try:
            if self._settings.is_sqlite:
                self._conn.executescript(_SQLITE_SCHEMA)
            else:
                with self._cursor() as cursor:
                    for statement in _MYSQL_SCHEMA:
                        cursor.execute(statement)
            self._conn.commit()
        except Exception as exc:  # noqa: BLE001
            raise DatabaseError(f"Failed to initialise schema: {exc}") from exc

    # -- queries --------------------------------------------------------------

    def query(self, sql: str, params: Sequence[Any] = ()) -> list[dict[str, Any]]:
        """Run a SELECT and return rows as a list of dicts."""
        with self._cursor() as cursor:
            cursor.execute(self.ph(sql), tuple(params))
            columns = [c[0] for c in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]

    def execute(self, sql: str, params: Sequence[Any] = ()) -> int:
        """Run an INSERT/UPDATE/DELETE and return the new row id (or rowcount).

        Raises:
            DuplicateRecordError: if a uniqueness constraint is violated.
            DatabaseError: for any other failure.
        """
        try:
            with self._cursor() as cursor:
                cursor.execute(self.ph(sql), tuple(params))
                self._conn.commit()
                return cursor.lastrowid if cursor.lastrowid else cursor.rowcount
        except Exception as exc:  # noqa: BLE001
            message = str(exc).lower()
            if "unique" in message or "duplicate" in message:
                raise DuplicateRecordError(str(exc)) from exc
            raise DatabaseError(f"Database operation failed: {exc}") from exc

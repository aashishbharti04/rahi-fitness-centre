"""Repositories — the only place that knows SQL.

Each repository wraps one table and exposes intention-revealing methods
(``add``, ``list_all`` …) instead of leaking queries into the UI. Every query is
parameterised, replacing the string-concatenated SQL of the original project.
"""

from __future__ import annotations

from .database import Database
from .models import Equipment, Member, User


class UserRepository:
    """Data access for application login accounts."""

    def __init__(self, db: Database) -> None:
        self._db = db

    def get_by_username(self, username: str) -> User | None:
        rows = self._db.query(
            "SELECT id, username, full_name, password_hash "
            "FROM users WHERE username = ?",
            (username,),
        )
        return User.from_row(rows[0]) if rows else None

    def create(self, username: str, password_hash: str, full_name: str) -> int:
        return self._db.execute(
            "INSERT INTO users (username, password_hash, full_name) VALUES (?, ?, ?)",
            (username, password_hash, full_name),
        )

    def count(self) -> int:
        return self._db.query("SELECT COUNT(*) AS n FROM users")[0]["n"]


class MemberRepository:
    """Data access for gym members (originally the ``custmer`` table)."""

    def __init__(self, db: Database) -> None:
        self._db = db

    def list_all(self) -> list[Member]:
        rows = self._db.query(
            "SELECT id, name, address, joined_date, amount_paid "
            "FROM members ORDER BY id"
        )
        return [Member.from_row(r) for r in rows]

    def add(self, name: str, address: str, joined_date: str, amount_paid: float) -> int:
        return self._db.execute(
            "INSERT INTO members (name, address, joined_date, amount_paid) "
            "VALUES (?, ?, ?, ?)",
            (name, address, joined_date, amount_paid),
        )

    def count(self) -> int:
        return self._db.query("SELECT COUNT(*) AS n FROM members")[0]["n"]


class EquipmentRepository:
    """Data access for gym equipment (originally the ``jim_items`` table)."""

    def __init__(self, db: Database) -> None:
        self._db = db

    def list_all(self) -> list[Equipment]:
        rows = self._db.query(
            "SELECT id, name, purchase_date, last_service_date, active_users "
            "FROM equipment ORDER BY id"
        )
        return [Equipment.from_row(r) for r in rows]

    def add(
        self,
        name: str,
        purchase_date: str,
        last_service_date: str | None,
        active_users: int,
    ) -> int:
        return self._db.execute(
            "INSERT INTO equipment "
            "(name, purchase_date, last_service_date, active_users) "
            "VALUES (?, ?, ?, ?)",
            (name, purchase_date, last_service_date, active_users),
        )

    def count(self) -> int:
        return self._db.query("SELECT COUNT(*) AS n FROM equipment")[0]["n"]

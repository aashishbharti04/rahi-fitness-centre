"""Typed domain models.

The original project passed raw tuples around (``row[0]``, ``row[1]`` …). These
dataclasses give every field a name and a type, which makes the rest of the code
self-documenting and lets static analysis catch mistakes.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class User:
    """An application login account."""

    id: int
    username: str
    full_name: str
    password_hash: str = ""

    @classmethod
    def from_row(cls, row: dict[str, Any]) -> User:
        return cls(
            id=row["id"],
            username=row["username"],
            full_name=row["full_name"],
            password_hash=row.get("password_hash", ""),
        )


@dataclass(frozen=True)
class Member:
    """A gym member (the original ``custmer`` table)."""

    id: int
    name: str
    address: str
    joined_date: str
    amount_paid: float

    @classmethod
    def from_row(cls, row: dict[str, Any]) -> Member:
        return cls(
            id=row["id"],
            name=row["name"],
            address=row["address"],
            joined_date=row["joined_date"],
            amount_paid=float(row["amount_paid"]),
        )


@dataclass(frozen=True)
class Equipment:
    """A piece of gym equipment (the original ``jim_items`` table)."""

    id: int
    name: str
    purchase_date: str
    last_service_date: str | None
    active_users: int

    @classmethod
    def from_row(cls, row: dict[str, Any]) -> Equipment:
        return cls(
            id=row["id"],
            name=row["name"],
            purchase_date=row["purchase_date"],
            last_service_date=row.get("last_service_date"),
            active_users=int(row["active_users"]),
        )

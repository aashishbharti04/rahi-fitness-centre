"""Shared pytest fixtures.

Tests run entirely against an in-memory SQLite database, so they need no server
and leave no files behind — making the suite fast and CI-friendly.
"""

from __future__ import annotations

import pytest

from fitness_centre.config import Settings
from fitness_centre.database import Database
from fitness_centre.repositories import (
    EquipmentRepository,
    MemberRepository,
    UserRepository,
)
from fitness_centre.services import AuthService, EquipmentService, MemberService


@pytest.fixture()
def db() -> Database:
    settings = Settings(backend="sqlite", sqlite_path=":memory:")
    database = Database(settings).connect()
    database.init_schema()
    yield database
    database.close()


@pytest.fixture()
def auth(db: Database) -> AuthService:
    return AuthService(UserRepository(db))


@pytest.fixture()
def members(db: Database) -> MemberService:
    return MemberService(MemberRepository(db))


@pytest.fixture()
def equipment(db: Database) -> EquipmentService:
    return EquipmentService(EquipmentRepository(db))

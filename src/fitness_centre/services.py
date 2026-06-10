"""Application services — business logic sitting between the UI and the data.

Services orchestrate validation, hashing and repository calls so the CLI layer
only deals with user interaction. This separation makes the logic unit-testable
without a terminal.
"""

from __future__ import annotations

from .exceptions import AuthenticationError, DuplicateRecordError
from .models import Equipment, Member, User
from .repositories import EquipmentRepository, MemberRepository, UserRepository
from .security import hash_password, verify_password
from .validators import (
    require_non_empty,
    validate_amount,
    validate_int,
    validate_password,
    validate_username,
)


class AuthService:
    """Sign-up and login, with hashing and validation."""

    def __init__(self, users: UserRepository) -> None:
        self._users = users

    def register(self, username: str, password: str, full_name: str) -> User:
        username = validate_username(username)
        validate_password(password)
        full_name = require_non_empty(full_name, "Full name")

        if self._users.get_by_username(username) is not None:
            raise DuplicateRecordError(f"Username '{username}' is already taken.")

        user_id = self._users.create(username, hash_password(password), full_name)
        return User(id=user_id, username=username, full_name=full_name)

    def login(self, username: str, password: str) -> User:
        username = require_non_empty(username, "Username")
        user = self._users.get_by_username(username)
        # Always run verification (even on a missing user) to avoid leaking, via
        # timing, whether the username exists.
        reference = user.password_hash if user else ("pbkdf2_sha256$1$00$00")
        ok = verify_password(password, reference)
        if not user or not ok:
            raise AuthenticationError("Invalid username or password.")
        return user


class MemberService:
    """Business operations for gym members."""

    def __init__(self, members: MemberRepository) -> None:
        self._members = members

    def list_members(self) -> list[Member]:
        return self._members.list_all()

    def add_member(
        self, name: str, address: str, joined_date: str, amount_paid: str | float
    ) -> Member:
        name = require_non_empty(name, "Member name")
        address = require_non_empty(address, "Address")
        joined_date = require_non_empty(joined_date, "Joined date")
        amount = validate_amount(amount_paid)
        member_id = self._members.add(name, address, joined_date, amount)
        return Member(member_id, name, address, joined_date, amount)


class EquipmentService:
    """Business operations for gym equipment."""

    def __init__(self, equipment: EquipmentRepository) -> None:
        self._equipment = equipment

    def list_equipment(self) -> list[Equipment]:
        return self._equipment.list_all()

    def add_equipment(
        self,
        name: str,
        purchase_date: str,
        last_service_date: str,
        active_users: str | int,
    ) -> Equipment:
        name = require_non_empty(name, "Equipment name")
        purchase_date = require_non_empty(purchase_date, "Purchase date")
        service_date = (last_service_date or "").strip() or None
        users = validate_int(active_users, "Active users", minimum=0)
        item_id = self._equipment.add(name, purchase_date, service_date, users)
        return Equipment(item_id, name, purchase_date, service_date, users)

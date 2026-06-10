"""Input validation helpers.

Centralising validation keeps the CLI thin and gives consistent, friendly error
messages. Every function raises :class:`ValidationError` on bad input and returns
a cleaned value on success.
"""

from __future__ import annotations

from .exceptions import ValidationError

MIN_PASSWORD_LENGTH = 6
MIN_USERNAME_LENGTH = 3


def require_non_empty(value: str, field: str) -> str:
    value = (value or "").strip()
    if not value:
        raise ValidationError(f"{field} must not be empty.")
    return value


def validate_username(value: str) -> str:
    value = require_non_empty(value, "Username")
    if len(value) < MIN_USERNAME_LENGTH:
        raise ValidationError(
            f"Username must be at least {MIN_USERNAME_LENGTH} characters."
        )
    if not all(ch.isalnum() or ch in "_-." for ch in value):
        raise ValidationError(
            "Username may only contain letters, digits, '_', '-' and '.'."
        )
    return value


def validate_password(value: str) -> str:
    if not value or len(value) < MIN_PASSWORD_LENGTH:
        raise ValidationError(
            f"Password must be at least {MIN_PASSWORD_LENGTH} characters."
        )
    return value


def validate_amount(raw: str) -> float:
    try:
        amount = float(str(raw).strip())
    except ValueError as exc:
        raise ValidationError("Amount must be a number.") from exc
    if amount < 0:
        raise ValidationError("Amount must not be negative.")
    return amount


def validate_int(raw: str, field: str, *, minimum: int | None = None) -> int:
    try:
        number = int(str(raw).strip())
    except ValueError as exc:
        raise ValidationError(f"{field} must be a whole number.") from exc
    if minimum is not None and number < minimum:
        raise ValidationError(f"{field} must be at least {minimum}.")
    return number

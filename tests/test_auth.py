from __future__ import annotations

import pytest

from fitness_centre.exceptions import (
    AuthenticationError,
    DuplicateRecordError,
    ValidationError,
)
from fitness_centre.services import AuthService


def test_register_and_login_roundtrip(auth: AuthService):
    user = auth.register("rahi_admin", "strongpass", "Rahi Admin")
    assert user.username == "rahi_admin"
    logged_in = auth.login("rahi_admin", "strongpass")
    assert logged_in.full_name == "Rahi Admin"


def test_login_with_wrong_password_fails(auth: AuthService):
    auth.register("rahi_admin", "strongpass", "Rahi Admin")
    with pytest.raises(AuthenticationError):
        auth.login("rahi_admin", "badpass")


def test_login_unknown_user_fails(auth: AuthService):
    with pytest.raises(AuthenticationError):
        auth.login("ghost", "whatever")


def test_duplicate_username_rejected(auth: AuthService):
    auth.register("rahi_admin", "strongpass", "Rahi Admin")
    with pytest.raises(DuplicateRecordError):
        auth.register("rahi_admin", "anotherpass", "Someone Else")


def test_weak_password_rejected(auth: AuthService):
    with pytest.raises(ValidationError):
        auth.register("rahi_admin", "123", "Rahi Admin")


def test_invalid_username_rejected(auth: AuthService):
    with pytest.raises(ValidationError):
        auth.register("ab", "strongpass", "Too Short")

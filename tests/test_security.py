from __future__ import annotations

import pytest

from fitness_centre.security import hash_password, verify_password


def test_hash_is_salted_and_not_plaintext():
    hashed = hash_password("secret123")
    assert "secret123" not in hashed
    assert hashed.startswith("pbkdf2_sha256$")
    # Two hashes of the same password differ thanks to per-call random salts.
    assert hash_password("secret123") != hashed


def test_verify_accepts_correct_password():
    hashed = hash_password("secret123")
    assert verify_password("secret123", hashed) is True


def test_verify_rejects_wrong_password():
    hashed = hash_password("secret123")
    assert verify_password("wrong", hashed) is False


def test_verify_handles_malformed_hash():
    assert verify_password("anything", "not-a-valid-hash") is False


def test_empty_password_raises():
    with pytest.raises(ValueError):
        hash_password("")

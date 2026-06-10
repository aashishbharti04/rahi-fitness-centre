from __future__ import annotations

from fitness_centre.database import Database


def test_schema_is_idempotent(db: Database):
    # Calling init_schema again must not raise.
    db.init_schema()
    assert db.query("SELECT COUNT(*) AS n FROM members")[0]["n"] == 0


def test_parameterised_query_prevents_injection(db: Database):
    # A classic injection payload must be treated as literal data, not SQL.
    payload = "Robert'); DROP TABLE members;--"
    db.execute(
        "INSERT INTO members (name, address, joined_date, amount_paid) "
        "VALUES (?, ?, ?, ?)",
        (payload, "addr", "2026-01-01", 0),
    )
    rows = db.query("SELECT name FROM members")
    # The table still exists and stored the payload verbatim.
    assert rows[0]["name"] == payload

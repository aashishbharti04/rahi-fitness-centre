from __future__ import annotations

import pytest

from fitness_centre.exceptions import ValidationError
from fitness_centre.services import EquipmentService, MemberService


def test_add_and_list_members(members: MemberService):
    assert members.list_members() == []
    members.add_member("Asha", "12 MG Road", "2026-01-10", "1500")
    members.add_member("Ravi", "9 Park Street", "2026-02-01", 2000)
    listing = members.list_members()
    assert [m.name for m in listing] == ["Asha", "Ravi"]
    assert listing[0].amount_paid == 1500.0


def test_member_requires_name(members: MemberService):
    with pytest.raises(ValidationError):
        members.add_member("", "addr", "2026-01-01", "100")


def test_member_rejects_negative_amount(members: MemberService):
    with pytest.raises(ValidationError):
        members.add_member("Asha", "addr", "2026-01-01", "-5")


def test_add_and_list_equipment(equipment: EquipmentService):
    assert equipment.list_equipment() == []
    item = equipment.add_equipment("Treadmill", "2025-12-01", "", "3")
    assert item.last_service_date is None
    listing = equipment.list_equipment()
    assert listing[0].name == "Treadmill"
    assert listing[0].active_users == 3


def test_equipment_rejects_non_integer_users(equipment: EquipmentService):
    with pytest.raises(ValidationError):
        equipment.add_equipment("Bike", "2025-01-01", "", "many")

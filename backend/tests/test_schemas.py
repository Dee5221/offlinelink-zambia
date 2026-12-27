import pytest
from datetime import date, datetime, timezone
from uuid import uuid4

from app.schemas.agricultural import FarmerRead, FarmRead, CropRead, ObservationRead

def test_farmer_read_schema_valid() -> None:
    data = {
        "farmer_id": uuid4(),
        "first_name": "John",
        "last_name": "Doe",
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc),
    }
    farmer = FarmerRead(**data)
    assert farmer.first_name == "John"

def test_farmer_blank_first_name_rejected() -> None:
    with pytest.raises(ValueError):
        FarmerRead(
            farmer_id=uuid4(),
            first_name="   ",
            last_name="Doe",
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
        )

def test_farmer_max_length_enforced() -> None:
    with pytest.raises(ValueError):
        FarmerRead(
            farmer_id=uuid4(),
            first_name="A" * 101,
            last_name="Doe",
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
        )

def test_crop_nullable_planting_date() -> None:
    data = {
        "crop_id": uuid4(),
        "farm_id": uuid4(),
        "crop_name": "Maize",
        "season": "Summer",
        "planting_date": None,
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc),
    }
    crop = CropRead(**data)
    assert crop.planting_date is None

def test_observation_notes_stripped_to_none() -> None:
    data = {
        "observation_id": uuid4(),
        "crop_id": uuid4(),
        "observation_date": date.today(),
        "observation_type": "Growth",
        "notes": "   ",
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc),
    }
    obs = ObservationRead(**data)
    assert obs.notes is None
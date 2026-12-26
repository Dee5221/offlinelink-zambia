from app.db.base import Base
from app.models import Crop, Farmer, Farm, Observation


def test_all_approved_domain_tables_are_registered() -> None:
    assert set(Base.metadata.tables) == {"farmers", "farms", "crops", "observations"}


def test_approved_text_lengths_are_mapped() -> None:
    assert Farmer.__table__.c.first_name.type.length == 100
    assert Farmer.__table__.c.last_name.type.length == 100
    assert Farm.__table__.c.farm_name.type.length == 150
    assert Farm.__table__.c.district.type.length == 100
    assert Crop.__table__.c.crop_name.type.length == 100
    assert Crop.__table__.c.season.type.length == 100
    assert Observation.__table__.c.observation_type.type.length == 100
    assert Observation.__table__.c.notes.type.length == 2000


def test_only_approved_domain_fields_are_nullable() -> None:
    nullable_columns = {
        f"{table.name}.{column.name}"
        for table in Base.metadata.tables.values()
        for column in table.columns
        if column.nullable
    }
    assert nullable_columns == {"crops.planting_date", "observations.notes"}


def test_parent_relationships_are_foreign_key_constrained() -> None:
    assert {fk.target_fullname for fk in Farm.__table__.c.farmer_id.foreign_keys} == {
        "farmers.farmer_id"
    }
    assert {fk.target_fullname for fk in Crop.__table__.c.farm_id.foreign_keys} == {
        "farms.farm_id"
    }
    assert {fk.target_fullname for fk in Observation.__table__.c.crop_id.foreign_keys} == {
        "crops.crop_id"
    }


def test_all_entities_have_required_logical_timestamps() -> None:
    for model in (Farmer, Farm, Crop, Observation):
        assert model.__table__.c.created_at.nullable is False
        assert model.__table__.c.updated_at.nullable is False
        assert model.__table__.c.created_at.type.timezone is True
        assert model.__table__.c.updated_at.type.timezone is True

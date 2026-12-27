from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

class FarmerBase(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)

    @field_validator("first_name", "last_name")
    @classmethod
    def strip_and_validate_text(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Field cannot be blank")
        return v

class FarmerRead(FarmerBase):
    model_config = ConfigDict(from_attributes=True)
    farmer_id: UUID
    created_at: datetime
    updated_at: datetime

class FarmBase(BaseModel):
    farm_name: str = Field(..., min_length=1, max_length=150)
    district: str = Field(..., min_length=1, max_length=100)
    farmer_id: UUID

    @field_validator("farm_name", "district")
    @classmethod
    def strip_and_validate_text(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Field cannot be blank")
        return v

class FarmRead(FarmBase):
    model_config = ConfigDict(from_attributes=True)
    farm_id: UUID
    created_at: datetime
    updated_at: datetime

class CropBase(BaseModel):
    crop_name: str = Field(..., min_length=1, max_length=100)
    season: str = Field(..., min_length=1, max_length=100)
    planting_date: date | None = None
    farm_id: UUID

    @field_validator("crop_name", "season")
    @classmethod
    def strip_and_validate_text(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Field cannot be blank")
        return v

class CropRead(CropBase):
    model_config = ConfigDict(from_attributes=True)
    crop_id: UUID
    created_at: datetime
    updated_at: datetime

class ObservationBase(BaseModel):
    observation_date: date
    observation_type: str = Field(..., min_length=1, max_length=100)
    notes: str | None = Field(None, max_length=2000)
    crop_id: UUID

    @field_validator("observation_type")
    @classmethod
    def strip_and_validate_text(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Field cannot be blank")
        return v
        
    @field_validator("notes")
    @classmethod
    def strip_notes(cls, v: str | None) -> str | None:
        if v is not None:
            v = v.strip()
            if not v:
                return None
        return v

class ObservationRead(ObservationBase):
    model_config = ConfigDict(from_attributes=True)
    observation_id: UUID
    created_at: datetime
    updated_at: datetime
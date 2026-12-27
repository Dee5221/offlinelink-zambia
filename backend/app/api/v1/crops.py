from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models.agricultural import Crop
from app.schemas.agricultural import CropRead

router = APIRouter(prefix="/crops", tags=["crops"])

@router.get("", response_model=list[CropRead])
def list_crops(db: Session = Depends(get_db)) -> list[Crop]:
    """Retrieve all crops. Read-only."""
    return db.query(Crop).all()

@router.get("/{crop_id}", response_model=CropRead)
def get_crop(crop_id: UUID, db: Session = Depends(get_db)) -> Crop:
    """Retrieve a specific crop by ID. Read-only."""
    crop = db.query(Crop).filter(Crop.crop_id == crop_id).first()
    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Crop with id '{crop_id}' was not found",
        )
    return crop
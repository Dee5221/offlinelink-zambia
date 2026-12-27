from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models.agricultural import Farm
from app.schemas.agricultural import FarmRead

router = APIRouter(prefix="/farms", tags=["farms"])

@router.get("", response_model=list[FarmRead])
def list_farms(db: Session = Depends(get_db)) -> list[Farm]:
    """Retrieve all farms. Read-only."""
    return db.query(Farm).all()

@router.get("/{farm_id}", response_model=FarmRead)
def get_farm(farm_id: UUID, db: Session = Depends(get_db)) -> Farm:
    """Retrieve a specific farm by ID. Read-only."""
    farm = db.query(Farm).filter(Farm.farm_id == farm_id).first()
    if not farm:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Farm with id '{farm_id}' was not found",
        )
    return farm
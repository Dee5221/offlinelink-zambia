from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models.agricultural import Farmer
from app.schemas.agricultural import FarmerRead

router = APIRouter(prefix="/farmers", tags=["farmers"])

@router.get("", response_model=list[FarmerRead])
def list_farmers(db: Session = Depends(get_db)) -> list[Farmer]:
    return db.query(Farmer).all()

@router.get("/{farmer_id}", response_model=FarmerRead)
def get_farmer(farmer_id: UUID, db: Session = Depends(get_db)) -> Farmer:
    farmer = db.query(Farmer).filter(Farmer.farmer_id == farmer_id).first()
    if not farmer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Farmer with id '{farmer_id}' was not found",
        )
    return farmer
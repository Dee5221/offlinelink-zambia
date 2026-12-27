from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models.agricultural import Observation
from app.schemas.agricultural import ObservationRead

router = APIRouter(prefix="/observations", tags=["observations"])

@router.get("", response_model=list[ObservationRead])
def list_observations(db: Session = Depends(get_db)) -> list[Observation]:
    """Retrieve all observations. Read-only."""
    return db.query(Observation).all()

@router.get("/{observation_id}", response_model=ObservationRead)
def get_observation(observation_id: UUID, db: Session = Depends(get_db)) -> Observation:
    """Retrieve a specific observation by ID. Read-only."""
    observation = db.query(Observation).filter(Observation.observation_id == observation_id).first()
    if not observation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Observation with id '{observation_id}' was not found",
        )
    return observation
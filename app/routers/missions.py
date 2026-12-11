"""REST endpoints for AstronautMission."""
from typing import List

from fastapi import APIRouter, Depends, Path, Query, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/missions", tags=["Astronaut Space Mission Management"])


@router.post("", response_model=schemas.AstronautMissionResponse, status_code=status.HTTP_201_CREATED)
def create(payload: schemas.AstronautMissionCreate, db: Session = Depends(get_db)):
    """Create a new record."""
    return crud.create_record(db, payload)


@router.get("", response_model=List[schemas.AstronautMissionResponse])
def list_all(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    """List all records with pagination."""
    return crud.get_all(db, skip, limit)


# Declared before /{record_id} so the static path is matched first.
@router.get("/active", response_model=List[schemas.AstronautMissionResponse])
def get_active_missions(db: Session = Depends(get_db)):
    """Retrieve all Active missions."""
    return crud.get_active_missions(db)


@router.get("/{record_id}", response_model=schemas.AstronautMissionResponse)
def get_one(record_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    """Get a single record. Returns 404 for an invalid mission ID."""
    return crud.get_by_id(db, record_id)


@router.put("/{record_id}", response_model=schemas.AstronautMissionResponse)
def update(payload: schemas.AstronautMissionUpdate, record_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    """Update one or more fields of a record."""
    return crud.update_record(db, record_id, payload)


@router.delete("/{record_id}", response_model=schemas.Message)
def delete(record_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    """Delete a record."""
    crud.delete_record(db, record_id)
    return {"message": f"Mission {record_id} deleted successfully"}

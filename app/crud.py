"""Data-access layer: all database operations for AstronautMission."""
from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas
from app.exceptions import EmptyUpdateError, ResourceNotFoundError

RESOURCE = "Mission"


def create_record(db: Session, payload: schemas.AstronautMissionCreate) -> models.AstronautMission:
    record = models.AstronautMission(**payload.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_all(db: Session, skip: int = 0, limit: int = 100) -> List[models.AstronautMission]:
    stmt = select(models.AstronautMission).order_by(models.AstronautMission.id).offset(skip).limit(limit)
    return list(db.scalars(stmt).all())


def get_by_id(db: Session, record_id: int) -> models.AstronautMission:
    record = db.get(models.AstronautMission, record_id)
    if record is None:
        raise ResourceNotFoundError(RESOURCE, record_id)
    return record


def update_record(db: Session, record_id: int, payload: schemas.AstronautMissionUpdate) -> models.AstronautMission:
    record = get_by_id(db, record_id)
    changes = payload.model_dump(exclude_unset=True)
    if not changes:
        raise EmptyUpdateError()
    for key, value in changes.items():
        setattr(record, key, value)
    db.commit()
    db.refresh(record)
    return record


def delete_record(db: Session, record_id: int) -> None:
    record = get_by_id(db, record_id)
    db.delete(record)
    db.commit()


def get_active_missions(db: Session) -> List[models.AstronautMission]:
    """Retrieve all Active missions."""
    stmt = select(models.AstronautMission).where(models.AstronautMission.mission_status == schemas.MissionStatus.ACTIVE.value).order_by(models.AstronautMission.id)
    return list(db.scalars(stmt).all())

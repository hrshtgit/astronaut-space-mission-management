"""Pydantic schemas: request validation and response serialization."""
from datetime import date, datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class MissionStatus(str, Enum):
    PLANNED = "Planned"
    ACTIVE = "Active"
    COMPLETED = "Completed"


class AstronautMissionBase(BaseModel):
    model_config = ConfigDict(use_enum_values=True, str_strip_whitespace=True)

    astronaut_name: str = Field(..., min_length=2, max_length=100, examples=['Shubhanshu Shukla'])
    astronaut_rank: Optional[str] = Field(default=None, max_length=60, examples=['Group Captain'])
    mission_name: str = Field(..., min_length=2, max_length=120, examples=['Gaganyaan-1'])
    spacecraft: str = Field(..., min_length=2, max_length=100, examples=['Gaganyaan Orbital Module'])
    launch_date: date = Field(..., examples=['2027-03-01'])
    mission_duration_days: int = Field(..., gt=0, description="Mission duration must be greater than zero", examples=[7])
    mission_status: MissionStatus = Field(default=MissionStatus.PLANNED, examples=['Planned'])


class AstronautMissionCreate(AstronautMissionBase):
    """Payload for creating a record."""


class AstronautMissionUpdate(BaseModel):
    """Payload for partial update — every field optional, same validation rules."""

    model_config = ConfigDict(use_enum_values=True, str_strip_whitespace=True)

    astronaut_name: Optional[str] = Field(default=None, min_length=2, max_length=100, examples=['Shubhanshu Shukla'])
    astronaut_rank: Optional[str] = Field(default=None, max_length=60, examples=['Group Captain'])
    mission_name: Optional[str] = Field(default=None, min_length=2, max_length=120, examples=['Gaganyaan-1'])
    spacecraft: Optional[str] = Field(default=None, min_length=2, max_length=100, examples=['Gaganyaan Orbital Module'])
    launch_date: Optional[date] = Field(default=None, examples=['2027-03-01'])
    mission_duration_days: Optional[int] = Field(default=None, gt=0, description="Mission duration must be greater than zero", examples=[7])
    mission_status: Optional[MissionStatus] = Field(default=None, examples=['Planned'])


class AstronautMissionResponse(AstronautMissionBase):
    model_config = ConfigDict(from_attributes=True, use_enum_values=True)

    id: int
    created_at: datetime
    updated_at: datetime


class Message(BaseModel):
    message: str

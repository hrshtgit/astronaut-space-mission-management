"""SQLAlchemy ORM model."""
from sqlalchemy import Column, Date, DateTime, Integer, String, func

from app.database import Base


class AstronautMission(Base):
    __tablename__ = "astronaut_missions"

    id = Column(Integer, primary_key=True, index=True)
    astronaut_name = Column(String(100), nullable=False)
    astronaut_rank = Column(String(60), nullable=True)
    mission_name = Column(String(120), nullable=False)
    spacecraft = Column(String(100), nullable=False)
    launch_date = Column(Date, nullable=False)
    mission_duration_days = Column(Integer, nullable=False)
    mission_status = Column(String(20), nullable=False, index=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def __repr__(self) -> str:
        return f"<AstronautMission id={self.id}>"

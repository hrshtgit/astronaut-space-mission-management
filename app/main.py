"""Application entry point."""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.exceptions import register_exception_handlers
from app.routers import missions


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Astronaut Space Mission Management System",
    description="A space research organization wants to manage astronauts assigned to different space missions.",
    version="1.0.0",
    lifespan=lifespan,
)

register_exception_handlers(app)
app.include_router(missions.router)


@app.get("/", tags=["Health"])
def health():
    return {"status": "ok", "service": "Astronaut Space Mission Management System", "docs": "/docs"}

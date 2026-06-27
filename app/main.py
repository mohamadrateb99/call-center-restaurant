"""FastAPI application entry point."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.database.base import Base
from app.database.session import engine
from app.models import User  # noqa: F401 — register ORM models with metadata
from app.routes.api import api_router
from app.routes.pages import router as pages_router
from fastapi.staticfiles import StaticFiles

@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


def create_app() -> FastAPI:
    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
        lifespan=lifespan,
    )
    application.mount("/static", StaticFiles(directory="app/static"), name="static")
    
    application.include_router(pages_router)
    application.include_router(api_router, prefix=settings.api_v1_prefix)
    return application


app = create_app()

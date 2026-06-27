"""Aggregates all API routers into a single mount point."""

from fastapi import APIRouter

from app.routes.auth import router as auth_router
from app.routes.restaurants import router as restaurants_router

api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(restaurants_router)
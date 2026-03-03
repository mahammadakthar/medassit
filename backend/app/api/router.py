"""Main API router — aggregates all sub-routers."""

from fastapi import APIRouter

from app.api.auth import router as auth_router
from app.api.health_profile import router as health_profile_router
from app.api.medications import router as medications_router
from app.api.appointments import router as appointments_router
from app.api.conversations import router as conversations_router
from app.api.gaps import router as gaps_router
from app.api.screenings import router as screenings_router

api_router = APIRouter(prefix="/api")

api_router.include_router(auth_router)
api_router.include_router(health_profile_router)
api_router.include_router(medications_router)
api_router.include_router(appointments_router)
api_router.include_router(conversations_router)
api_router.include_router(gaps_router)
api_router.include_router(screenings_router)

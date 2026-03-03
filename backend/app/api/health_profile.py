"""Health profile API endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_current_user
from app.services.health_profile_service import HealthProfileService
from app.schemas.health_profile import HealthProfileCreate, HealthProfileUpdate, HealthProfileResponse
from app.models.user import User

router = APIRouter(prefix="/health-profile", tags=["Health Profile"])


@router.get("", response_model=HealthProfileResponse | None)
async def get_profile(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = HealthProfileService(db)
    return await service.get_by_user(current_user.id)


@router.put("", response_model=HealthProfileResponse)
async def upsert_profile(
    data: HealthProfileCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = HealthProfileService(db)
    return await service.upsert(current_user.id, data)


@router.patch("", response_model=HealthProfileResponse)
async def update_profile(
    data: HealthProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = HealthProfileService(db)
    return await service.upsert(current_user.id, data)


@router.patch("/conditions", response_model=HealthProfileResponse)
async def update_conditions(
    data: dict,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = HealthProfileService(db)
    return await service.update_conditions(current_user.id, data.get("conditions", []))


@router.patch("/allergies", response_model=HealthProfileResponse)
async def update_allergies(
    data: dict,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = HealthProfileService(db)
    return await service.update_allergies(current_user.id, data.get("allergies", []))

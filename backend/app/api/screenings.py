"""Screening API endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_current_user
from app.services.screening_service import ScreeningService
from app.schemas.screening import ScreeningCreate, ScreeningUpdate, ScreeningResponse
from app.models.user import User

router = APIRouter(prefix="/screenings", tags=["Screenings"])


@router.get("", response_model=list[ScreeningResponse])
async def list_screenings(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = ScreeningService(db)
    return await service.list_by_user(current_user.id)


@router.get("/{screening_id}", response_model=ScreeningResponse)
async def get_screening(
    screening_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = ScreeningService(db)
    return await service.get(screening_id, current_user.id)


@router.post("", response_model=ScreeningResponse, status_code=201)
async def create_screening(
    data: ScreeningCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = ScreeningService(db)
    return await service.create(current_user.id, data)


@router.put("/{screening_id}", response_model=ScreeningResponse)
async def update_screening(
    screening_id: str,
    data: ScreeningUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = ScreeningService(db)
    return await service.update(screening_id, current_user.id, data)


@router.delete("/{screening_id}", status_code=204)
async def delete_screening(
    screening_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = ScreeningService(db)
    await service.delete(screening_id, current_user.id)

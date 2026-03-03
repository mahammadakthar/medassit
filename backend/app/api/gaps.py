"""Gap detection API endpoints."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_current_user
from app.services.gap_detection_service import GapDetectionService
from app.schemas.gap import GapResponse, GapStatusUpdate
from app.models.user import User

router = APIRouter(prefix="/gaps", tags=["Gap Detection"])


@router.get("", response_model=list[GapResponse])
async def list_gaps(
    status: str | None = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = GapDetectionService(db)
    return await service.list_by_user(current_user.id, status=status)


@router.get("/{gap_id}", response_model=GapResponse)
async def get_gap(
    gap_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = GapDetectionService(db)
    return await service.get(gap_id, current_user.id)


@router.patch("/{gap_id}/status", response_model=GapResponse)
async def update_gap_status(
    gap_id: str,
    data: GapStatusUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = GapDetectionService(db)
    return await service.update_status(gap_id, current_user.id, data.status)

"""Medication API endpoints."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_current_user
from app.services.medication_service import MedicationService
from app.schemas.medication import MedicationCreate, MedicationUpdate, MedicationResponse
from app.models.user import User

router = APIRouter(prefix="/medications", tags=["Medications"])


@router.get("", response_model=list[MedicationResponse])
async def list_medications(
    active_only: bool = Query(False),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = MedicationService(db)
    return await service.list_by_user(current_user.id, active_only=active_only)


@router.get("/{medication_id}", response_model=MedicationResponse)
async def get_medication(
    medication_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = MedicationService(db)
    return await service.get(medication_id, current_user.id)


@router.post("", response_model=MedicationResponse, status_code=201)
async def create_medication(
    data: MedicationCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = MedicationService(db)
    return await service.create(current_user.id, data)


@router.put("/{medication_id}", response_model=MedicationResponse)
async def update_medication(
    medication_id: str,
    data: MedicationUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = MedicationService(db)
    return await service.update(medication_id, current_user.id, data)


@router.delete("/{medication_id}", status_code=204)
async def delete_medication(
    medication_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = MedicationService(db)
    await service.delete(medication_id, current_user.id)

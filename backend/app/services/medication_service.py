"""Medication service."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.medication import Medication
from app.schemas.medication import MedicationCreate, MedicationUpdate
from app.core.exceptions import NotFoundError


class MedicationService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_by_user(self, user_id: str, active_only: bool = False) -> list[Medication]:
        stmt = select(Medication).where(Medication.user_id == user_id)
        if active_only:
            stmt = stmt.where(Medication.is_active == True)
        stmt = stmt.order_by(Medication.created_at.desc())
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def get(self, medication_id: str, user_id: str) -> Medication:
        result = await self.db.execute(
            select(Medication).where(Medication.id == medication_id, Medication.user_id == user_id)
        )
        med = result.scalar_one_or_none()
        if med is None:
            raise NotFoundError("Medication", medication_id)
        return med

    async def create(self, user_id: str, data: MedicationCreate) -> Medication:
        med = Medication(user_id=user_id, **data.model_dump())
        self.db.add(med)
        await self.db.commit()
        await self.db.refresh(med)
        return med

    async def update(self, medication_id: str, user_id: str, data: MedicationUpdate) -> Medication:
        med = await self.get(medication_id, user_id)
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(med, field, value)
        await self.db.commit()
        await self.db.refresh(med)
        return med

    async def delete(self, medication_id: str, user_id: str) -> None:
        med = await self.get(medication_id, user_id)
        await self.db.delete(med)
        await self.db.commit()

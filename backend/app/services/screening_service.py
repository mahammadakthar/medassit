"""Screening service."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.screening import Screening
from app.schemas.screening import ScreeningCreate, ScreeningUpdate
from app.core.exceptions import NotFoundError


class ScreeningService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_by_user(self, user_id: str) -> list[Screening]:
        result = await self.db.execute(
            select(Screening).where(Screening.user_id == user_id).order_by(Screening.next_due)
        )
        return list(result.scalars().all())

    async def get(self, screening_id: str, user_id: str) -> Screening:
        result = await self.db.execute(
            select(Screening).where(Screening.id == screening_id, Screening.user_id == user_id)
        )
        scr = result.scalar_one_or_none()
        if scr is None:
            raise NotFoundError("Screening", screening_id)
        return scr

    async def create(self, user_id: str, data: ScreeningCreate) -> Screening:
        scr = Screening(user_id=user_id, **data.model_dump())
        self.db.add(scr)
        await self.db.commit()
        await self.db.refresh(scr)
        return scr

    async def update(self, screening_id: str, user_id: str, data: ScreeningUpdate) -> Screening:
        scr = await self.get(screening_id, user_id)
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(scr, field, value)
        await self.db.commit()
        await self.db.refresh(scr)
        return scr

    async def delete(self, screening_id: str, user_id: str) -> None:
        scr = await self.get(screening_id, user_id)
        await self.db.delete(scr)
        await self.db.commit()

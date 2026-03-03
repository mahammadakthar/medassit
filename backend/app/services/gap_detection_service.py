"""Gap detection service."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.diagnosis_gap import DiagnosisGap
from app.core.exceptions import NotFoundError


class GapDetectionService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_by_user(self, user_id: str, status: str | None = None) -> list[DiagnosisGap]:
        stmt = select(DiagnosisGap).where(DiagnosisGap.user_id == user_id)
        if status:
            stmt = stmt.where(DiagnosisGap.status == status)
        stmt = stmt.order_by(DiagnosisGap.created_at.desc())
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def get(self, gap_id: str, user_id: str) -> DiagnosisGap:
        result = await self.db.execute(
            select(DiagnosisGap).where(DiagnosisGap.id == gap_id, DiagnosisGap.user_id == user_id)
        )
        gap = result.scalar_one_or_none()
        if gap is None:
            raise NotFoundError("DiagnosisGap", gap_id)
        return gap

    async def update_status(self, gap_id: str, user_id: str, status: str) -> DiagnosisGap:
        gap = await self.get(gap_id, user_id)
        gap.status = status
        await self.db.commit()
        await self.db.refresh(gap)
        return gap

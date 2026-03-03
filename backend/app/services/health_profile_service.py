"""Health profile service."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.health_profile import HealthProfile
from app.schemas.health_profile import HealthProfileCreate, HealthProfileUpdate


class HealthProfileService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_user(self, user_id: str) -> HealthProfile | None:
        result = await self.db.execute(
            select(HealthProfile).where(HealthProfile.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def upsert(self, user_id: str, data: HealthProfileCreate | HealthProfileUpdate) -> HealthProfile:
        """Create or update health profile (upsert behavior)."""
        profile = await self.get_by_user(user_id)
        if profile is None:
            profile = HealthProfile(user_id=user_id)
            self.db.add(profile)

        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(profile, field, value)

        await self.db.commit()
        await self.db.refresh(profile)
        return profile

    async def update_conditions(self, user_id: str, conditions: list[str]) -> HealthProfile:
        profile = await self.get_by_user(user_id)
        if profile is None:
            profile = HealthProfile(user_id=user_id)
            self.db.add(profile)
        profile.conditions = conditions
        await self.db.commit()
        await self.db.refresh(profile)
        return profile

    async def update_allergies(self, user_id: str, allergies: list[str]) -> HealthProfile:
        profile = await self.get_by_user(user_id)
        if profile is None:
            profile = HealthProfile(user_id=user_id)
            self.db.add(profile)
        profile.allergies = allergies
        await self.db.commit()
        await self.db.refresh(profile)
        return profile

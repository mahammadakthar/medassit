"""Appointment service."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.appointment import Appointment
from app.schemas.appointment import AppointmentCreate, AppointmentUpdate
from app.core.exceptions import NotFoundError


class AppointmentService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_by_user(self, user_id: str, status: str | None = None) -> list[Appointment]:
        stmt = select(Appointment).where(Appointment.user_id == user_id)
        if status:
            stmt = stmt.where(Appointment.status == status)
        stmt = stmt.order_by(Appointment.appointment_date.desc())
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def get(self, appointment_id: str, user_id: str) -> Appointment:
        result = await self.db.execute(
            select(Appointment).where(Appointment.id == appointment_id, Appointment.user_id == user_id)
        )
        appt = result.scalar_one_or_none()
        if appt is None:
            raise NotFoundError("Appointment", appointment_id)
        return appt

    async def create(self, user_id: str, data: AppointmentCreate) -> Appointment:
        appt = Appointment(user_id=user_id, **data.model_dump())
        self.db.add(appt)
        await self.db.commit()
        await self.db.refresh(appt)
        return appt

    async def update(self, appointment_id: str, user_id: str, data: AppointmentUpdate) -> Appointment:
        appt = await self.get(appointment_id, user_id)
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(appt, field, value)
        await self.db.commit()
        await self.db.refresh(appt)
        return appt

    async def delete(self, appointment_id: str, user_id: str) -> None:
        appt = await self.get(appointment_id, user_id)
        await self.db.delete(appt)
        await self.db.commit()

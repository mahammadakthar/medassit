"""Appointment Co-Pilot Agent — real-time assistant during visits."""

from app.agents.base_agent import BaseAgent
from app.agents.prompts import APPOINTMENT_COPILOT_PROMPT


class AppointmentCopilotAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            system_prompt=APPOINTMENT_COPILOT_PROMPT,
            collection_name="conversation_memory",
        )

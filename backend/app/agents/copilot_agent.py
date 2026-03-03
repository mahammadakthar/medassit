"""Co-Pilot Agent — main conversational health assistant."""

from app.agents.base_agent import BaseAgent
from app.agents.prompts import COPILOT_PROMPT


class CopilotAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            system_prompt=COPILOT_PROMPT,
            collection_name="patient_health_history",
        )

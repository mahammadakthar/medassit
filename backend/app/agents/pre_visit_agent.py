"""Pre-Visit Intelligence Agent."""

from app.agents.base_agent import BaseAgent
from app.agents.prompts import PRE_VISIT_PROMPT


class PreVisitAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            system_prompt=PRE_VISIT_PROMPT,
            collection_name="patient_health_history",
        )

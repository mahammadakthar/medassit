"""Drug & Treatment Optimization Agent."""

from app.agents.base_agent import BaseAgent
from app.agents.prompts import DRUG_OPTIMIZATION_PROMPT


class DrugOptimizationAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            system_prompt=DRUG_OPTIMIZATION_PROMPT,
            collection_name="medical_knowledge",
        )

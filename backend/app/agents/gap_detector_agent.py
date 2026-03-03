"""Diagnosis Gap Detector Agent."""

from app.agents.base_agent import BaseAgent
from app.agents.prompts import GAP_DETECTOR_PROMPT


class GapDetectorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            system_prompt=GAP_DETECTOR_PROMPT,
            collection_name="gap_detection_context",
        )

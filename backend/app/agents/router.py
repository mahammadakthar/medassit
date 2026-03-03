"""Agent router — maps agent_type strings to agent instances."""

from app.agents.copilot_agent import CopilotAgent
from app.agents.drug_optimization_agent import DrugOptimizationAgent
from app.agents.pre_visit_agent import PreVisitAgent
from app.agents.gap_detector_agent import GapDetectorAgent
from app.agents.appointment_copilot_agent import AppointmentCopilotAgent
from app.agents.base_agent import BaseAgent

# Agent registry
AGENTS: dict[str, type[BaseAgent]] = {
    "copilot": CopilotAgent,
    "drug_optimization": DrugOptimizationAgent,
    "pre_visit": PreVisitAgent,
    "gap_detector": GapDetectorAgent,
    "appointment_copilot": AppointmentCopilotAgent,
}


def get_agent(agent_type: str) -> BaseAgent:
    """Get an agent instance by type."""
    agent_cls = AGENTS.get(agent_type)
    if agent_cls is None:
        # Default to copilot
        agent_cls = CopilotAgent
    return agent_cls()

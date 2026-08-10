from google.adk.agents import Agent
from app.core.prompt import DRAFTER_SYSTEM_INSTRUCTION

drafter_agent = Agent(
    name="drafter_agent",
    model="gemini-2.0-pro",
    description="Drafter Agent for writing compelling LinkedIn posts based on stylistic profiles.",
    instruction=DRAFTER_SYSTEM_INSTRUCTION
)

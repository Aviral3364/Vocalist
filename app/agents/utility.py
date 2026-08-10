from google.adk.agents import Agent
from app.core.prompt import UTILITY_SYSTEM_INSTRUCTION

utility_agent = Agent(
    name="utility_agent",
    model="gemini-2.0-flash",
    description="Utility Agent for formatting LinkedIn posts.",
    instruction=UTILITY_SYSTEM_INSTRUCTION
)

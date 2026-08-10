from google.adk.agents import Agent
from app.core.prompt import CRITIC_SYSTEM_INSTRUCTION

critic_agent = Agent(
    name="critic_agent",
    model="gemini-2.0-pro",
    description="Critic Agent that reviews drafts against a strict stylistic profile.",
    instruction=CRITIC_SYSTEM_INSTRUCTION
)

from google.adk.agents import Agent
from app.core.prompt import CRITIC_SYSTEM_INSTRUCTION
from pydantic import BaseModel, Field

class CriticReview(BaseModel):
    """Explicit JSON schema for the Critic Agent's response."""
    approved: bool = Field(description="Set to true if the draft perfectly matches the tone and style. False if it needs revisions.")
    feedback: str = Field(description="If approved is False, provide 1-2 sentences of specific, actionable feedback. If True, leave empty.")

critic_agent = Agent(
    name="critic_agent",
    model="gemini-2.0-pro",
    description="Critic Agent that reviews drafts and outputs strict JSON.",
    instruction=CRITIC_SYSTEM_INSTRUCTION,
    response_model=CriticReview
)

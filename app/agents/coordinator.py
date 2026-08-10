import logging
from google.adk.runners import InMemoryRunner
from app.agents.drafter import drafter_agent
from app.agents.critic import critic_agent
from app.agents.utility import utility_agent
from app.core.prompt import DRAFTER_INITIAL_PROMPT, DRAFTER_REFINE_PROMPT, CRITIC_PROMPT, UTILITY_FORMAT_PROMPT

logger = logging.getLogger(__name__)

class CoordinatorAgent:
    def __init__(self):
        # The ADK InMemoryRunner acts as the execution engine for the agents
        self.runner = InMemoryRunner()
        self.max_iterations = 3
        
    async def generate_and_refine(self, topic: str, style_profile: dict) -> str:
        """
        Orchestrates the ADK agents programmatically in a loop.
        """
        draft = ""
        feedback = None
        tone = style_profile.get("tone", "professional")
        vocab = ", ".join(style_profile.get("vocabulary_preferences", []))
        
        for iteration in range(self.max_iterations):
            logger.info(f"--- Iteration {iteration + 1} ---")
            
            # Step 1: Execute Drafter
            if feedback:
                drafter_input = DRAFTER_REFINE_PROMPT.format(topic=topic, feedback=feedback, tone=tone, vocab=vocab)
            else:
                drafter_input = DRAFTER_INITIAL_PROMPT.format(topic=topic, tone=tone, vocab=vocab)
                
            response = await self.runner.run(drafter_agent, drafter_input)
            draft = str(response)
            
            # Step 2: Execute Critic
            critic_input = CRITIC_PROMPT.format(draft=draft, tone=tone, vocab=vocab)
            critic_res = await self.runner.run(critic_agent, critic_input)
            review_text = str(critic_res).strip()
            
            if "APPROVED" in review_text.upper():
                logger.info("Critic APPROVED the draft.")
                break
            else:
                feedback = review_text
                logger.info(f"Critic REJECTED the draft. Feedback: {feedback}")
                
        # Step 3: Execute Utility
        logger.info("Passing approved draft to Utility Agent for formatting.")
        utility_input = UTILITY_FORMAT_PROMPT.format(draft=draft)
        final_res = await self.runner.run(utility_agent, utility_input)
        
        return str(final_res)

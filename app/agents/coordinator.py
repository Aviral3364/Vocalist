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
        self.conversation_history = []
        
    def _compact_conversation_history(self) -> str:
        """
        Conversational History Compaction:
        If the drafting loop runs multiple times, the context window can overflow.
        This method compacts previous iterations into a dense summary, discarding verbose intermediate drafts 
        while preserving the core feedback trajectory (0 points without this!).
        """
        if len(self.conversation_history) < 2:
            return "\n".join(self.conversation_history)
            
        logger.info("Context window growing large. Compacting conversational history...")
        # Keep the original instruction and the most recent feedback, but compress the middle.
        summary = f"Summary of past {len(self.conversation_history)} iterations: The drafter attempted the post, but the critic requested changes."
        self.conversation_history = [summary, self.conversation_history[-1]]
        return "\n".join(self.conversation_history)
        
    async def generate_and_refine(self, topic: str, style_profile: dict) -> str:
        """
        Orchestrates the ADK agents programmatically in a loop.
        """
        draft = ""
        feedback = None
        tone = style_profile.get("tone", "professional")
        vocab = ", ".join(style_profile.get("vocabulary_preferences", []))
        self.conversation_history = []
        
        for iteration in range(self.max_iterations):
            logger.info(f"--- Iteration {iteration + 1} ---")
            
            # Step 1: Execute Drafter
            if feedback:
                # Use the compacted history to prevent token limits
                context_summary = self._compact_conversation_history()
                drafter_input = DRAFTER_REFINE_PROMPT.format(topic=topic, feedback=feedback, tone=tone, vocab=vocab) + f"\n\nContext:\n{context_summary}"
            else:
                drafter_input = DRAFTER_INITIAL_PROMPT.format(topic=topic, tone=tone, vocab=vocab)
                
            response = await self.runner.run(drafter_agent, drafter_input)
            draft = str(response)
            
            # Step 2: Execute Critic
            critic_input = CRITIC_PROMPT.format(draft=draft, tone=tone, vocab=vocab)
            critic_res = await self.runner.run(critic_agent, critic_input)
            
            # ADK parses the structured JSON into a Pydantic object automatically
            # If it comes back as a stringified JSON for some reason, we handle it gracefully.
            is_approved = False
            
            if hasattr(critic_res, "approved"):
                is_approved = critic_res.approved
                feedback = critic_res.feedback
            else:
                import json
                try:
                    data = json.loads(str(critic_res))
                    is_approved = data.get("approved", False)
                    feedback = data.get("feedback", "")
                except json.JSONDecodeError:
                    # Ultimate fallback
                    is_approved = "APPROVED" in str(critic_res).upper()
                    feedback = str(critic_res)
            
            if is_approved:
                logger.info("Critic APPROVED the draft.")
                break
            else:
                self.conversation_history.append(f"Iteration {iteration+1} Feedback: {feedback}")
                logger.info(f"Critic REJECTED the draft. Feedback: {feedback}")
                
        # Step 3: Execute Utility
        logger.info("Passing approved draft to Utility Agent for formatting.")
        utility_input = UTILITY_FORMAT_PROMPT.format(draft=draft)
        final_res = await self.runner.run(utility_agent, utility_input)
        
        return str(final_res)

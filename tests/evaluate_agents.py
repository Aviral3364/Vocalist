import json
import asyncio
import logging
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from app.agents.drafter import drafter_agent
from app.core.prompt import DRAFTER_INITIAL_PROMPT

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --- LLM-as-a-Judge Agent ---
judge_agent = Agent(
    name="llm_judge",
    model="gemini-2.0-pro",
    description="LLM-as-a-Judge for evaluating LinkedIn agent drafts.",
    instruction="""You are an expert AI evaluator and editorial critic. 
You will be provided with a draft LinkedIn post, the requested Style Profile (tone & vocab), and the Expected Criteria.
Evaluate how well the draft followed the criteria, mimicked the tone, and successfully used the vocabulary.

Output your evaluation as a strict JSON object with exactly two keys:
1. "score": an integer from 1 to 10.
2. "reasoning": a 1-2 sentence explanation of why you gave this score.

Do NOT output markdown blocks (like ```json). Just the raw JSON string.
"""
)

async def run_evaluation():
    logger.info("Loading test cases from tests/test_cases.json...")
    with open("tests/test_cases.json", "r") as f:
        test_cases = json.load(f)
        
    runner = InMemoryRunner()
    
    results = []
    
    for idx, tc in enumerate(test_cases):
        logger.info(f"--- Evaluating [{tc['id']}] ({idx+1}/{len(test_cases)}) ---")
        
        topic = tc["topic"]
        tone = tc["style_profile"]["tone"]
        vocab = ", ".join(tc["style_profile"]["vocabulary_preferences"])
        criteria = tc["expected_criteria"]
        
        # 1. Ask the Drafter to generate the post
        drafter_input = DRAFTER_INITIAL_PROMPT.format(topic=topic, tone=tone, vocab=vocab)
        logger.info("Generating draft...")
        draft_res = await runner.run(drafter_agent, drafter_input)
        draft_text = str(draft_res)
        
        # 2. Ask the Judge to evaluate the post
        judge_input = f"DRAFT:\n{draft_text}\n\nREQUESTED TONE: {tone}\nREQUESTED VOCAB: {vocab}\nEXPECTED CRITERIA: {criteria}"
        logger.info("Judging draft...")
        eval_res = await runner.run(judge_agent, judge_input)
        
        try:
            # Parse the strict JSON output from the Judge
            evaluation = json.loads(str(eval_res))
            logger.info(f"Score: {evaluation.get('score')}/10 | Reasoning: {evaluation.get('reasoning')}")
        except json.JSONDecodeError:
            logger.error(f"Failed to parse Judge output as JSON: {eval_res}")
            evaluation = {"score": 0, "reasoning": "Failed to parse JSON."}
            
        results.append({
            "id": tc["id"],
            "score": evaluation.get("score"),
            "reasoning": evaluation.get("reasoning")
        })
        
    # Calculate average score
    scores = [r["score"] for r in results if isinstance(r["score"], int)]
    avg_score = sum(scores) / len(scores) if scores else 0
    
    logger.info("=========================================")
    logger.info(f"EVALUATION COMPLETE. Average Score: {avg_score:.1f}/10")
    logger.info("=========================================")

if __name__ == "__main__":
    # Ensure you have GOOGLE_API_KEY set in your environment before running this!
    asyncio.run(run_evaluation())

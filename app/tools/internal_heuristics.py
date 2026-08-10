import re
from pydantic import BaseModel, Field

class HookInput(BaseModel):
    """Explicit JSON schema for the analyze_hook_strength tool."""
    hook: str = Field(..., description="The proposed opening line for the LinkedIn post. It should be 1-2 sentences maximum, provided as a plain text string.")

def analyze_hook_strength(input_data: HookInput) -> str:
    """
    Analyzes the first line (hook) of a LinkedIn post using Vocalist's custom internal algorithm.
    Use this tool to test your opening line before finalizing the draft to ensure it will grab attention.
    """
    hook = input_data.hook
    if not hook or not isinstance(hook, str):
        return "Error: You provided an invalid hook. You MUST pass a non-empty string representing your proposed opening line."
        
    score = 100
    feedback = []
    
    # 1. Length check
    if len(hook) > 120:
        score -= 20
        feedback.append("Too long: Keep the opening line under 120 characters.")
    elif len(hook) < 30:
        score -= 10
        feedback.append("A bit too short: Might lack context.")
        
    # 2. Number check
    if not re.search(r'\d', hook):
        score -= 15
        feedback.append("Missing numbers: Consider adding a statistic or timeframe (e.g., '5 ways', 'In 2023').")
        
    # 3. Question check
    if '?' in hook:
        feedback.append("Uses a question: Good for engagement, but don't make it rhetorical.")
        
    # 4. Cliché check
    cliches = ["excited to announce", "humbled and honored", "i am thrilled", "in today's fast-paced"]
    for cliche in cliches:
        if cliche.lower() in hook.lower():
            score -= 30
            feedback.append(f"Contains cliché '{cliche}': Rephrase to sound more authentic.")
            
    if score >= 90:
        return f"Hook Score: {score}/100. Excellent! { ' '.join(feedback) }"
    elif score >= 70:
        return f"Hook Score: {score}/100. Good, but could be punchier. { ' '.join(feedback) } Please revise and try again."
    else:
        return f"Hook Score: {score}/100. Needs a total rewrite. { ' '.join(feedback) } Please revise and try again."

def get_banned_cliches() -> str:
    """
    Returns a strict, internally maintained list of overused LinkedIn buzzwords that MUST be avoided.
    Call this tool before drafting to remind yourself what words to penalize.
    
    Args:
        No arguments are required for this tool.
        
    Returns:
        str: A comma-separated string list of banned corporate clichés.
    """
    banned_words = [
        "Synergy", 
        "Think outside the box", 
        "Deep dive", 
        "New normal", 
        "Unprecedented times",
        "Growth hacking",
        "Game changer"
    ]
    return "CRITICAL RULE - AVOID THESE EXACT WORDS IN YOUR DRAFT: " + ", ".join(banned_words)

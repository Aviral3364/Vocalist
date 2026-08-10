import re

def analyze_hook_strength(hook: str) -> str:
    """
    Analyzes the first line (hook) of a LinkedIn post using Vocalist's custom internal algorithm.
    Use this tool to test your opening line before finalizing the draft to ensure it will grab attention.
    """
    score = 100
    feedback = []
    
    # 1. Length check
    if len(hook) > 120:
        score -= 20
        feedback.append("Too long: Keep the opening line under 120 characters.")
    elif len(hook) < 30:
        score -= 10
        feedback.append("A bit too short: Might lack context.")
        
    # 2. Number check (hooks with numbers perform 30% better)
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
        return f"Hook Score: {score}/100. Good, but could be punchier. { ' '.join(feedback) }"
    else:
        return f"Hook Score: {score}/100. Needs a rewrite. { ' '.join(feedback) }"

def get_banned_cliches() -> str:
    """
    Returns a strict, internally maintained list of overused LinkedIn buzzwords that MUST be avoided.
    Call this tool before drafting to remind yourself what words to penalize.
    """
    # In a real app, this might pull from a dynamic database of trending annoying corporate jargon
    banned_words = [
        "Synergy", 
        "Think outside the box", 
        "Deep dive", 
        "New normal", 
        "Unprecedented times",
        "Growth hacking",
        "Game changer"
    ]
    return "AVOID THESE WORDS: " + ", ".join(banned_words)

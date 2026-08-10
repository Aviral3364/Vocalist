from app.tools.internal_heuristics import analyze_hook_strength, get_banned_cliches, HookInput

def test_analyze_hook_strength_excellent():
    # Perfect hook: Good length, has a number, no cliches
    hook = "5 ways I scaled my agentic workflow in 2023."
    result = analyze_hook_strength(HookInput(hook=hook))
    assert "Score: 100/100" in result, f"Expected 100/100, got: {result}"
    assert "Excellent!" in result

def test_analyze_hook_strength_cliche():
    # Hook containing a banned cliche
    hook = "I am thrilled to announce my new 5 step system."
    result = analyze_hook_strength(HookInput(hook=hook))
    assert "Score: 70/100" in result, f"Expected penalty for cliche, got: {result}"
    assert "cliché" in result

def test_analyze_hook_strength_missing_number():
    # Hook missing a statistic or number
    hook = "How I scaled my agentic workflow quickly."
    result = analyze_hook_strength(HookInput(hook=hook))
    assert "Score: 85/100" in result, f"Expected 85/100 for missing number, got: {result}"
    assert "Missing numbers" in result

def test_analyze_hook_strength_too_long():
    # Hook exceeding 120 characters
    hook = "In this post I am going to explain exactly how you can build an agentic workflow in Python 3 using 5 different libraries over the weekend."
    result = analyze_hook_strength(HookInput(hook=hook))
    assert "Score: 80/100" in result
    assert "Too long" in result

def test_banned_cliches():
    cliches = get_banned_cliches()
    assert "Synergy" in cliches
    assert "CRITICAL RULE" in cliches

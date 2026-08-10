from google.adk.agents import Agent
from app.core.prompt import DRAFTER_SYSTEM_INSTRUCTION
from app.tools.search import web_search
from app.tools.scraper import scrape_url
from app.tools.internal_heuristics import analyze_hook_strength, get_banned_cliches

drafter_agent = Agent(
    name="drafter_agent",
    model="gemini-2.0-pro",
    description="Drafter Agent for writing compelling LinkedIn posts based on stylistic profiles.",
    instruction=DRAFTER_SYSTEM_INSTRUCTION,
    tools=[web_search, scrape_url, analyze_hook_strength, get_banned_cliches]
)

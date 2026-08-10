from duckduckgo_search import DDGS
import logging

logger = logging.getLogger(__name__)

def web_search(query: str) -> str:
    """
    Searches the web for recent information, news, or facts about a topic.
    Use this tool when the draft requires up-to-date facts, statistics, or external context.
    """
    logger.info(f"Tool executed: web_search for query '{query}'")
    try:
        results = DDGS().text(query, max_results=3)
        
        # Format the top 3 results into a readable string for the LLM
        formatted_results = "\n".join([f"- {r['title']}: {r['body']}" for r in results])
        return formatted_results if formatted_results else "No results found."
    except Exception as e:
        logger.error(f"Search failed: {e}")
        return f"Search failed: {e}"

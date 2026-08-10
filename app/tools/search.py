from duckduckgo_search import DDGS
from pydantic import BaseModel, Field
import logging

logger = logging.getLogger(__name__)

class SearchInput(BaseModel):
    """Explicit JSON schema for the web_search tool."""
    query: str = Field(..., description="The specific search string or keywords to query on the web. Keep it concise and specific (e.g., 'OpenAI latest model release date').")

def web_search(input_data: SearchInput) -> str:
    """
    Searches the web for recent information, news, or facts about a topic.
    Use this tool when the draft requires up-to-date facts, statistics, or external context.
    """
    query = input_data.query
    logger.info(f"Tool executed: web_search for query '{query}'")
    
    if not query or not isinstance(query, str):
        return "Error: Invalid query provided. You must provide a valid, non-empty string for the 'query' parameter."
        
    try:
        results = DDGS().text(query, max_results=3)
        formatted_results = "\n".join([f"- {r['title']}: {r['body']}" for r in results])
        
        if not formatted_results:
            return "Error: No results found for your query. Try broadening your search terms or using synonyms."
            
        return formatted_results
    except Exception as e:
        logger.error(f"Search failed: {e}")
        return f"Error: The search engine is currently unavailable ({str(e)}). Do NOT retry the exact same query. Proceed to write the draft using your best general knowledge, but avoid stating hard statistics if you cannot verify them."

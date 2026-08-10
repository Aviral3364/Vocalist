from duckduckgo_search import DDGS
import logging

logger = logging.getLogger(__name__)

def web_search(query: str) -> str:
    """
    Searches the web for recent information, news, or facts about a topic.
    Use this tool when the draft requires up-to-date facts, statistics, or external context.
    
    Args:
        query (str): The specific search string or keywords to query on the web. Keep it concise and specific (e.g., 'OpenAI latest model release date').
        
    Returns:
        str: A formatted string containing the top search results, or guidance on how to recover if the search fails.
    """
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

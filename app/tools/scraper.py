import requests
from bs4 import BeautifulSoup
import logging

logger = logging.getLogger(__name__)

def scrape_url(url: str) -> str:
    """
    Scrapes and reads the text content of a given URL.
    Use this tool when the user provides a link and asks you to summarize, react to, or write a post about it.
    """
    logger.info(f"Tool executed: scrape_url for URL '{url}'")
    try:
        # Define a standard user-agent so websites don't block the request immediately
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        
        response = requests.get(url, headers=headers, timeout=5)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract main text by finding all paragraphs
        paragraphs = soup.find_all('p')
        text = "\n".join([p.get_text().strip() for p in paragraphs if p.get_text().strip()])
        
        # Limit to the first 3000 characters to avoid overflowing the LLM context window
        if len(text) > 3000:
            return text[:3000] + "\n...[Content Truncated]"
        
        return text if text else "No readable paragraph text found on the page."
    except Exception as e:
        logger.error(f"Failed to scrape URL {url}: {e}")
        return f"Failed to read the content from the URL: {e}"

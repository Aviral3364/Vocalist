import requests
from bs4 import BeautifulSoup
import logging

logger = logging.getLogger(__name__)

def scrape_url(url: str) -> str:
    """
    Scrapes and reads the text content of a given URL.
    Use this tool when the user provides a link and asks you to summarize, react to, or write a post about it.
    
    Args:
        url (str): The fully qualified URL of the web page to scrape (e.g., 'https://example.com/article-name').
        
    Returns:
        str: The extracted text content from the webpage, or explicit instructions on how to proceed if scraping fails.
    """
    logger.info(f"Tool executed: scrape_url for URL '{url}'")
    
    if not url or not url.startswith("http"):
        return "Error: Invalid URL provided. The 'url' parameter must be a fully qualified string starting with http:// or https://."
        
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        
        response = requests.get(url, headers=headers, timeout=5)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract main text by finding all paragraphs
        paragraphs = soup.find_all('p')
        text = "\n".join([p.get_text().strip() for p in paragraphs if p.get_text().strip()])
        
        if not text:
             return "Error: The webpage loaded successfully, but no readable paragraph text was found. This might be a video or image-heavy page. Proceed by inferring context from the URL itself, or ask the user for a summary."
             
        # Limit to the first 3000 characters to avoid overflowing the LLM context window
        if len(text) > 3000:
            return text[:3000] + "\n...[Content Truncated]"
        
        return text
    except requests.exceptions.Timeout:
        return "Error: The website took too long to respond. Do NOT retry this URL. Try using the web_search tool to find summaries of this specific topic or URL."
    except requests.exceptions.RequestException as e:
        return f"Error: Failed to fetch the URL due to a network restriction ({str(e)}). The site might be blocking AI scrapers (e.g., Paywalls or Bot Protection). Do NOT retry. Rely on the web_search tool or write the post using general knowledge."
    except Exception as e:
        logger.error(f"Failed to parse URL {url}: {e}")
        return "Error: An unexpected parsing error occurred. Do NOT retry. Proceed using your best general knowledge about the URL's topic."

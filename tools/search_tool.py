from utils.logger import logger
from googlesearch import search

def search_web(query: str, num_results: int = 5) -> str:
    """
    Searches the web using Google Search.
    Args:
        query: The search query.
        num_results: Number of results to return.
    """
    logger.info(f"Searching web for: {query}")
    try:
        results = []
        for result in search(query, num_results=num_results, advanced=True):
            results.append(f"Title: {result.title}\nURL: {result.url}\nDescription: {result.description}\n")
        
        if not results:
            return "No results found."
            
        return "\n---\n".join(results)
    except Exception as e:
        logger.error(f"Search failed: {e}")
        return f"Error searching web: {str(e)}"

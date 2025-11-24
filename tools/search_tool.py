from utils.logger import logger

async def search_web(query: str) -> str:
    """
    Mock Google Search Tool.
    In production, this would use Serper or Google Custom Search API.
    """
    logger.info(f"Searching web for: {query}")
    # Mock response for now
    return f"Search results for {query}: Market is volatile. AI stocks are rising."

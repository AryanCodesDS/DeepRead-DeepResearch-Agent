import os
from langchain_community.tools.tavily_search import TavilySearchResults
from dotenv import load_dotenv

load_dotenv()

def get_search_tool():
    """Initialize the Tavily search tool."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not found in environment variables.")
    
    return TavilySearchResults(
        tavily_api_key=api_key,
        max_results=3
    )

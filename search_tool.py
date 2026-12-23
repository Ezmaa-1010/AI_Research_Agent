"""A free web search tool (no API key needed) that the agent can use."""

from crewai.tools import tool
from ddgs import DDGS


@tool("web_search", max_usage_count=3)
def web_search(query: str) -> str:
    """Search the web. Input is a short search query.
    Returns the title, link and summary of the top results."""
    try:
        results = DDGS().text(query, max_results=5)
    except Exception as error:
        return f"Search failed: {error}. Try a different, shorter query."

    if not results:
        return "No results found. Try a different query."

    # Keep each summary short so we stay inside Groq's free token limit.
    return "\n\n".join(
        f"Title: {r.get('title', '')}\n"
        f"Link: {r.get('href', '')}\n"
        f"Summary: {r.get('body', '')[:300]}"
        for r in results
    )

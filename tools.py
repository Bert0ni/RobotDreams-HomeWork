import json
import os
from pathlib import Path

import trafilatura
from ddgs import DDGS
from langchain_core.tools import tool

from config import settings


@tool
def web_search(query: str, max_results: int = 5) -> str:
    """Search the internet using DuckDuckGo. Returns a list of results with title, URL, and snippet.

    Args:
        query: The search query string.
        max_results: Maximum number of results to return (default: 5).

    Returns:
        JSON string with search results containing title, url, and snippet for each result.
    """
    try:
        ddgs = DDGS()
        raw_results = ddgs.text(
            query, max_results=max_results or settings.max_search_results
        )

        results = []
        for r in raw_results:
            results.append(
                {
                    "title": r.get("title", ""),
                    "url": r.get("href", ""),
                    "snippet": r.get("body", ""),
                }
            )

        if not results:
            return json.dumps({"message": "No results found", "results": []})

        return json.dumps({"results": results}, ensure_ascii=False)

    except Exception as e:
        return json.dumps({"error": f"Search failed: {str(e)}", "results": []})


@tool
def read_url(url: str) -> str:
    """Read and extract the main text content from a web page URL.

    Uses trafilatura to extract clean text, ignoring navigation, ads, and boilerplate.
    Content is truncated to fit within context limits.

    Args:
        url: The full URL of the web page to read.

    Returns:
        The extracted text content of the page, truncated to max_url_content_length characters.
    """
    max_length = settings.max_url_content_length

    try:
        downloaded = trafilatura.fetch_url(url)
        if downloaded is None:
            return f"Error: Could not fetch URL '{url}'. The page may be unavailable or blocked."

        text = trafilatura.extract(downloaded)
        if text is None or not text.strip():
            return f"Error: Could not extract text from '{url}'. The page may have no readable content."

        if len(text) > max_length:
            text = (
                text[:max_length]
                + f"\n\n[... content truncated at {max_length} characters]"
            )

        return text

    except Exception as e:
        return f"Error reading URL '{url}': {str(e)}"


@tool
def write_report(filename: str, content: str) -> str:
    """Save a Markdown report to a file in the output directory.

    Args:
        filename: Name of the file (e.g., 'research_report.md'). Will be saved in the output directory.
        content: The full Markdown content of the report.

    Returns:
        Confirmation message with the full path to the saved file.
    """
    try:
        output_dir = Path(settings.output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        if not filename.endswith(".md"):
            filename += ".md"

        filepath = output_dir / filename

        filepath.write_text(content, encoding="utf-8")

        abs_path = filepath.resolve()
        return f"Report saved successfully to: {abs_path}"

    except Exception as e:
        return f"Error saving report: {str(e)}"

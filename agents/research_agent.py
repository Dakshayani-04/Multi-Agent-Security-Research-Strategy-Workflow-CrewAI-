from __future__ import annotations

import os
from typing import Any, Dict, List

from crewai import Agent
from crewai.tools import BaseTool
from langchain_community.utilities import SerpAPIWrapper


class SerpAPISecuritySearchTool(BaseTool):
    """Tool that uses SerpAPI to search fresh cybersecurity intelligence."""

    name: str = "serpapi_security_search"
    description: str = (
        "Search recent cybersecurity intelligence from the web. "
        "Use specific queries like 'latest CVEs in healthcare 2026'."
    )

    def _run(self, query: str) -> str:
        api_key = os.getenv("SERPAPI_API_KEY")
        if not api_key:
            return (
                "SERPAPI_API_KEY is not set. Configure it in your environment "
                "to enable live web research."
            )

        search = SerpAPIWrapper(
            serpapi_api_key=api_key,
            params={
                "engine": "google",
                "hl": "en",
                "gl": "us",
                "num": "10",
            },
        )

        try:
            raw_results = search.results(query)
        except Exception as exc:  # pragma: no cover - network/runtime dependent
            return f"SerpAPI search failed: {exc}"

        return self._format_results(raw_results)

    def _format_results(self, raw_results: Dict[str, Any]) -> str:
        organic_results: List[Dict[str, Any]] = raw_results.get("organic_results", [])
        if not organic_results:
            return "No organic search results returned for this query."

        lines: List[str] = []
        for item in organic_results[:5]:
            title = item.get("title", "Untitled")
            snippet = item.get("snippet", "No summary available.")
            link = item.get("link", "No link")
            lines.append(f"- {title}\n  Summary: {snippet}\n  Source: {link}")

        return "\n".join(lines)


def create_research_agent(llm_model: str = "gpt-4o-mini") -> Agent:
    """Create the Data Research Agent.

    Example:
        agent = create_research_agent()
    """

    return Agent(
        role="Cyber Threat Data Research Agent",
        goal=(
            "Collect accurate, timely intelligence on vulnerabilities, malware, "
            "ransomware, and public breach reports related to the research topic."
        ),
        backstory=(
            "You are an elite threat intelligence researcher in a cybersecurity "
            "consulting firm. You specialize in evidence-backed findings and source quality."
        ),
        tools=[SerpAPISecuritySearchTool()],
        llm=llm_model,
        allow_delegation=False,
        verbose=True,
    )

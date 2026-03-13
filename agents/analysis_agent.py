from __future__ import annotations

from crewai import Agent


def create_analysis_agent(llm_model: str = "gpt-4o-mini") -> Agent:
    """Create the Threat Analysis Agent.

    Example:
        agent = create_analysis_agent("gpt-4o-mini")
    """

    return Agent(
        role="Threat Analysis Agent",
        goal=(
            "Analyze collected threat data, identify patterns, estimate severity "
            "and likelihood, and classify cyber risks into clear categories."
        ),
        backstory=(
            "You are a senior cyber risk analyst known for converting noisy "
            "intelligence into clear, defensible risk assessments."
        ),
        llm=llm_model,
        allow_delegation=False,
        verbose=True,
    )

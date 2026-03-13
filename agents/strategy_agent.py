from __future__ import annotations

from crewai import Agent


def create_strategy_agent(llm_model: str = "gpt-4o-mini") -> Agent:
    """Create the Strategy Consultant Agent.

    Example:
        agent = create_strategy_agent()
    """

    return Agent(
        role="Cybersecurity Strategy Consultant Agent",
        goal=(
            "Translate threat analysis into executive-ready strategic decisions, "
            "business policies, and mitigation roadmaps."
        ),
        backstory=(
            "You are a board-level security strategy consultant at a top firm, "
            "trusted to advise executives under uncertainty."
        ),
        llm=llm_model,
        allow_delegation=False,
        verbose=True,
    )

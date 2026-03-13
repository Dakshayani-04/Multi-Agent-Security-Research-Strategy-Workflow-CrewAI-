from __future__ import annotations

from crewai import Agent, Task


def create_research_task(agent: Agent, topic: str) -> Task:
    """Step 1: Gather current cyber threat intelligence."""

    return Task(
        description=(
            "Research the topic '{topic}' with a focus on recent cybersecurity threats. "
            "Collect evidence about vulnerabilities, malware campaigns, ransomware trends, "
            "and known breach incidents from reputable sources. "
            "Prioritize findings from the last 12 months where possible."
        ),
        expected_output=(
            "A markdown report with sections: Key Findings, Notable Incidents, "
            "Top Vulnerabilities (with CVE references if available), and Source Links."
        ),
        agent=agent,
        async_execution=False,
    )


def create_analysis_task(agent: Agent, research_task: Task) -> Task:
    """Step 2: Analyze and classify threats from research output."""

    return Task(
        description=(
            "Analyze the research findings and identify threat patterns. "
            "Score each major threat for severity and likelihood (Low/Medium/High), "
            "and classify threats into categories such as ransomware, supply chain, "
            "cloud misconfiguration, insider risk, or credential compromise."
        ),
        expected_output=(
            "A markdown analysis containing: Threat Categories, Pattern Summary, "
            "Risk Matrix table (Threat | Severity | Likelihood), and Top 3 priorities."
        ),
        context=[research_task],
        agent=agent,
        async_execution=False,
    )


def create_strategy_task(agent: Agent, analysis_task: Task, topic: str) -> Task:
    """Step 3: Produce an executive-grade strategy report."""

    return Task(
        description=(
            "Using the threat analysis, produce an executive strategy report for topic '{topic}'. "
            "Include a concise executive summary, strategic recommendations, "
            "policy implications, and a practical 30-60-90 day action roadmap. "
            "Write for C-level decision makers."
        ),
        expected_output=(
            "A polished markdown report titled 'Cybersecurity Strategic Risk Report' with: "
            "Top Threats Detected, Overall Risk Level, Recommended Strategic Actions, "
            "and Business Policy Recommendations."
        ),
        context=[analysis_task],
        agent=agent,
        async_execution=False,
    )

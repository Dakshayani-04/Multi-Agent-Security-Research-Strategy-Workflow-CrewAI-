# Multi-Agent Security Research & Strategy Workflow (CrewAI)

A consulting-style AI system where multiple agents collaborate to research cybersecurity threats, analyze risk, and produce executive strategy recommendations.

## Why This Project

This project demonstrates how **multi-agent AI orchestration** can replicate a real consulting team workflow:

- **Research Analyst** collects evidence and market intelligence
- **Risk Analyst** turns evidence into structured risk assessment
- **Strategy Consultant** converts risk insights into board-ready decisions

The result is a decision-support system for executives who need actionable cybersecurity strategy, not just raw technical findings.

## Architecture Overview

### Agents

1. **Data Research Agent**

- Searches current cybersecurity intelligence using SerpAPI
- Collects vulnerabilities, malware trends, ransomware campaigns, and breach reporting

2. **Threat Analysis Agent**

- Analyzes collected findings
- Identifies risk patterns
- Scores severity and likelihood
- Classifies threats into categories

3. **Strategy Consultant Agent**

- Produces executive summary
- Recommends strategic mitigations and business security policies
- Generates decision-focused report and action roadmap

### Collaboration Workflow

1. Research Agent gathers threat intelligence
2. Threat Analysis Agent processes and categorizes risks
3. Strategy Consultant Agent delivers final executive report

The workflow is orchestrated in **sequential mode** through CrewAI for deterministic handoff between agents.

## Project Structure

```text
multi-agent-security/
  agents/
    research_agent.py
    analysis_agent.py
    strategy_agent.py
  workflow/
    crew_setup.py
    tasks.py
  app/
    streamlit_app.py
  requirements.txt
  README.md
```

## Setup

### 1. Create and activate virtual environment

```bash
python -m venv .venv
.venv\\Scripts\\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Set the following variables in your shell or `.env`:

```bash
OPENAI_API_KEY=your_openai_key
SERPAPI_API_KEY=your_serpapi_key
OPENAI_MODEL=gpt-4o-mini
```

Notes:

- `SERPAPI_API_KEY` is required for live internet research.
- If SerpAPI key is missing, the research tool returns a clear warning message.

## Run the Streamlit Dashboard

From the project root:

```bash
streamlit run app/streamlit_app.py
```

## Dashboard Features

- Enter a cybersecurity research topic
- Run the full multi-agent workflow
- View outputs from all 3 agents
- Download final executive report as PDF

## Example Topic

- `Emerging ransomware and cloud security threats in healthcare`

## Example Report Pattern

**Cybersecurity Strategic Risk Report**

Top Threats Detected:

- Supply chain attack vulnerabilities
- Ransomware targeting healthcare systems
- Cloud infrastructure misconfigurations

Risk Level: High

Recommended Strategic Actions:

- Implement zero trust architecture
- Perform quarterly security audits
- Deploy automated vulnerability scanning

## How Multi-Agent AI Works Here

Each agent is optimized for a distinct function and receives context from previous tasks. This creates specialization and better quality than a single prompt pipeline.

- Research quality improves due to explicit evidence gathering behavior
- Analysis quality improves through dedicated risk modeling instructions
- Strategy quality improves because recommendations are generated from analyzed inputs

## Why This Mimics Consulting Teams

The pipeline mirrors classic consulting structure:

- **Discovery phase**: gather market and incident evidence
- **Diagnostic phase**: identify root patterns and quantify exposure
- **Recommendation phase**: synthesize findings into executive decisions

This division of labor improves traceability and decision confidence.

## Executive Decision Support Value

The system helps leadership teams:

- Prioritize investments by risk severity and likelihood
- Align security roadmap with business impact
- Convert technical threat data into policy-level actions
- Accelerate strategy generation during fast-moving threat events

## Real-World Cybersecurity Consulting Applications

- Quarterly threat intelligence briefings for boards
- M&A cyber due diligence support
- Sector-specific risk tracking (healthcare, finance, retail)
- Incident trend reporting and strategic response planning
- Security program modernization recommendations

## Quick Developer Example (Python)

```python
from workflow.crew_setup import run_security_workflow

result = run_security_workflow(
    topic="Supply chain attacks impacting SaaS companies",
    llm_model="gpt-4o-mini",
)

print(result["executive_report"])
```

## Notes

- This is a reference architecture and can be extended with internal threat feeds, SIEM exports, or governance workflows.
- You can switch model variants from the Streamlit sidebar.
- For production usage, add caching, source validation scoring, and report versioning.

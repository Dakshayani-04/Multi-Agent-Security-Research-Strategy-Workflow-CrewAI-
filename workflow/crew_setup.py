from __future__ import annotations

from typing import Dict, Tuple

from crewai import Crew, Process, Task

from agents.analysis_agent import create_analysis_agent
from agents.research_agent import create_research_agent
from agents.strategy_agent import create_strategy_agent
from workflow.tasks import create_analysis_task, create_research_task, create_strategy_task


TaskMap = Dict[str, Task]


def create_security_crew(topic: str, llm_model: str = "gpt-4o-mini") -> Tuple[Crew, TaskMap]:
    """Create a sequential CrewAI workflow with three specialized agents."""

    research_agent = create_research_agent(llm_model=llm_model)
    analysis_agent = create_analysis_agent(llm_model=llm_model)
    strategy_agent = create_strategy_agent(llm_model=llm_model)

    research_task = create_research_task(agent=research_agent, topic=topic)
    analysis_task = create_analysis_task(agent=analysis_agent, research_task=research_task)
    strategy_task = create_strategy_task(agent=strategy_agent, analysis_task=analysis_task, topic=topic)

    crew = Crew(
        agents=[research_agent, analysis_agent, strategy_agent],
        tasks=[research_task, analysis_task, strategy_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew, {
        "research": research_task,
        "analysis": analysis_task,
        "strategy": strategy_task,
    }


def _extract_task_output(task: Task) -> str:
    """Safely extract text from CrewAI task output objects across versions."""

    output = getattr(task, "output", None)
    if output is None:
        return "No task output available."

    raw_text = getattr(output, "raw", None)
    if raw_text:
        return str(raw_text)

    return str(output)


def _extract_final_output(result: object) -> str:
    raw_text = getattr(result, "raw", None)
    if raw_text:
        return str(raw_text)
    return str(result)


def run_security_workflow(topic: str, llm_model: str = "gpt-4o-mini") -> Dict[str, str]:
    """Execute the full consulting-style workflow and return all major outputs.

    Example:
        outputs = run_security_workflow("Ransomware threats in healthcare")
    """

    crew, task_map = create_security_crew(topic=topic, llm_model=llm_model)
    final_result = crew.kickoff(inputs={"topic": topic})

    return {
        "topic": topic,
        "research_findings": _extract_task_output(task_map["research"]),
        "analysis_summary": _extract_task_output(task_map["analysis"]),
        "executive_report": _extract_task_output(task_map["strategy"]),
        "final_output": _extract_final_output(final_result),
    }

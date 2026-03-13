from __future__ import annotations

import sys
import textwrap
from io import BytesIO
from pathlib import Path

import streamlit as st
from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas

# Ensure project root is importable when running `streamlit run app/streamlit_app.py`.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from workflow.crew_setup import run_security_workflow  # noqa: E402


st.set_page_config(
    page_title="Multi-Agent Security Strategy Dashboard",
    page_icon="shield",
    layout="wide",
)

st.title("Multi-Agent Security Research & Strategy Workflow")
st.caption("CrewAI + LangChain + OpenAI + SerpAPI")


def build_pdf(report_title: str, report_body: str) -> bytes:
    """Convert markdown-like report text to a simple PDF document."""

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=LETTER)
    width, height = LETTER
    y = height - 50

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, report_title)
    y -= 30

    pdf.setFont("Helvetica", 10)
    wrapped_lines = []
    for raw_line in report_body.splitlines():
        cleaned = raw_line.strip()
        if not cleaned:
            wrapped_lines.append("")
            continue
        wrapped_lines.extend(textwrap.wrap(cleaned, width=95))

    for line in wrapped_lines:
        if y < 50:
            pdf.showPage()
            pdf.setFont("Helvetica", 10)
            y = height - 50
        pdf.drawString(50, y, line)
        y -= 14

    pdf.save()
    return buffer.getvalue()


with st.sidebar:
    st.subheader("Workflow Inputs")
    topic = st.text_input(
        "Research Topic",
        value="Emerging ransomware and cloud security threats in healthcare",
        help="Describe the cybersecurity domain or threat landscape to investigate.",
    )
    llm_model = st.selectbox("OpenAI Model", ["gpt-4o-mini", "gpt-4.1-mini", "gpt-4.1"], index=0)
    run_button = st.button("Run Multi-Agent Workflow", type="primary", use_container_width=True)


if run_button:
    if not topic.strip():
        st.error("Please provide a research topic.")
    else:
        with st.spinner("Agents are collaborating on your cybersecurity strategy report..."):
            try:
                result = run_security_workflow(topic=topic, llm_model=llm_model)
                st.session_state["workflow_result"] = result
            except Exception as exc:
                st.exception(exc)


result = st.session_state.get("workflow_result")
if result:
    st.success("Workflow completed successfully.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Research Agent Output")
        st.markdown(result["research_findings"])

        st.subheader("Threat Analysis Agent Output")
        st.markdown(result["analysis_summary"])

    with col2:
        st.subheader("Strategy Consultant Executive Report")
        report_text = result.get("executive_report") or result.get("final_output", "")
        st.markdown(report_text)

        pdf_bytes = build_pdf("Cybersecurity Strategic Risk Report", report_text)
        st.download_button(
            label="Download Report as PDF",
            data=pdf_bytes,
            file_name="cybersecurity_strategic_risk_report.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

    with st.expander("Raw Final Output"):
        st.text(result.get("final_output", ""))
else:
    st.info("Run the workflow to generate a consulting-style cybersecurity strategy report.")

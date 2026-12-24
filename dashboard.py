"""Interactive local marketing research dashboard."""
import json
import os
import streamlit as st
from marketing_ai.service import execute
from marketing_ai.examples import EXAMPLES
from marketing_ai.ai import interpret
from marketing_ai.structured import recommendations
from marketing_ai.providers import HTTPProvider, ProviderError
from marketing_ai.reports import export_json, export_markdown

st.set_page_config(page_title="Marketing AI Toolkit", layout="wide")
st.title("Marketing AI Toolkit")
st.caption("Evidence-based research · Ten-agent development preview")
examples = EXAMPLES
task = st.sidebar.selectbox("Marketing agent", list(examples))
provider = st.sidebar.selectbox("AI provider", ["Offline"] if os.getenv("MARKETING_OFFLINE_ONLY") == "1" else ["Offline", "anthropic", "openai", "gemini", "ollama"])
model = st.sidebar.text_input("Model ID") if provider != "Offline" else ""
consent = st.sidebar.checkbox("Send evidence to selected provider") if provider != "Offline" else False
structured = st.sidebar.checkbox("Structured AI recommendations") if provider != "Offline" else False
st.sidebar.caption("Cloud requests may incur costs. Configure keys in your environment. Never enter confidential data.")
raw = st.text_area("Input JSON", json.dumps(examples[task], indent=2), key="input_" + task, height=260)
if st.button("Run analysis", type="primary"):
    st.session_state.pop("report", None)
    try:
        result = execute(task, json.loads(raw))
        report = {"task": task, "evidence": result}
        if provider != "Offline":
            if not consent or not model.strip():
                raise ValueError("Confirm data sharing and enter a model ID")
            report["ai_recommendations"] = (recommendations if structured else interpret)(task, result, HTTPProvider(provider, model.strip()))
        st.session_state["report"] = report
    except (ValueError, TypeError, KeyError, AttributeError, ProviderError):
        st.error("Check input JSON, required fields, consent and provider configuration.")
if "report" in st.session_state:
    report = st.session_state["report"]
    st.subheader("Latest report: " + report["task"])
    st.json(report["evidence"])
    if "ai_recommendations" in report:
        if isinstance(report["ai_recommendations"], dict):
            st.json(report["ai_recommendations"])
        else:
            st.text(report["ai_recommendations"])
    a, b = st.columns(2)
    a.download_button("Download JSON", export_json(report), "marketing-report.json", "application/json")
    b.download_button("Download Markdown", export_markdown(report), "marketing-report.md", "text/markdown")

if os.getenv("MARKETING_OFFLINE_ONLY") != "1":
    from marketing_ai.research import research
    from marketing_ai.research_exports import export
    st.header("Live research preview")
    brand=st.text_input("Research brand","Adya Organics")
    website=st.text_input("Research website","https://adyaorganics.com")
    keywords=st.text_area("Keywords (one per line)","bilona ghee\ncold pressed mustard oil")
    live_consent=st.checkbox("Send research queries to configured external sources")
    if st.button("Run live research",disabled=not live_consent):
        st.session_state.pop("live_report",None)
        try:
            st.session_state["live_report"]=research(brand,website,keywords.splitlines())
        except (ValueError,RuntimeError):
            st.error("Research failed; check configuration.")
    if "live_report" in st.session_state:
        st.json(st.session_state["live_report"])
        for fmt in ("json","xlsx","pdf"):
            try:
                st.download_button("Research "+fmt,export(st.session_state["live_report"],fmt),"research."+fmt)
            except ImportError:
                st.caption("Install research extra for "+fmt)

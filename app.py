"""The web page. Run by Streamlit."""

import os

# These must be set before CrewAI is imported.
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"

import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Type a topic. The agent searches the web and writes a report.")

# The key is stored in Streamlit's "Secrets", never in your code.
try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error("Add GROQ_API_KEY in your app's Settings → Secrets, then reload.")
    st.stop()

topic = st.text_input("Research topic", placeholder="e.g. Solar energy in Pakistan")

if st.button("Write report", type="primary"):
    if not topic.strip():
        st.warning("Please type a topic first.")
    else:
        with st.spinner("Researching... this can take a minute or two."):
            try:
                st.session_state.report = run_research(topic.strip(), api_key)
            except Exception as error:
                st.session_state.pop("report", None)
                st.error(
                    "The research did not finish. If the message mentions a "
                    "rate limit, wait a minute and try again."
                )
                st.code(str(error))

# session_state keeps the report on screen when you click Download.
if "report" in st.session_state:
    st.markdown(st.session_state.report)
    st.download_button(
        "Download report",
        data=st.session_state.report,
        file_name="research_report.md",
        mime="text/markdown",
    )

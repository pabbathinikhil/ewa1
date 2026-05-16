import streamlit as st


st.set_page_config(
    page_title="SAP EWA RAG Assistant",
    page_icon="SAP",
    layout="wide",
)

if "history" not in st.session_state:
    st.session_state.history = []

st.sidebar.title("SAP EWA RAG Assistant")
st.sidebar.markdown(
    "Ask questions about your current SAP EarlyWatch Alert report. "
    "The app uses the latest FAISS vector store built from your report files in `data/`."
)
st.sidebar.info(
    "**Monthly workflow:**\n"
    "1. Add the latest HTML report to `data/`\n"
    "2. Run `python build_vectorstore.py`\n"
    "3. Refresh this app and ask questions"
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    "### Example questions\n"
    "- What are the current critical issues?\n"
    "- What HANA or database concerns were found?\n"
    "- Which security risks need immediate action?\n"
    "- What performance warnings should I address?\n"
    "- Summarize the system health and recommendations."
)
st.sidebar.markdown("---")
st.sidebar.caption(
    "If the app returns no results, rebuild the vector store with the latest report."
)

st.title("SAP EWA RAG Assistant")
st.markdown(
    "Query the SAP EarlyWatch Alert report using retrieval-augmented generation. "
    "Answers are grounded in report sections and enhanced by Gemini."
)

question = st.text_area("Ask a question about the report", height=180)

col1, col2, col3 = st.columns([1, 1, 0.8])
with col1:
    ask_button = st.button("Ask the report")
with col2:
    clear_button = st.button("Clear chat")
with col3:
    st.write("\n")
    st.write("\n")
    st.markdown("**Hint:** `What are the critical issues in this report?`")

if clear_button:
    st.session_state.history = []
    st.rerun()

if ask_button:
    if not question.strip():
        st.warning("Please enter a question before asking.")
    else:
        with st.spinner("Searching the report and generating an answer..."):
            try:
                from app.rag_chain import ask_rag

                result = ask_rag(question)
            except Exception as exc:
                st.error(f"Unable to generate an answer: {exc}")
            else:
                st.session_state.history.insert(0, result)

if st.session_state.history:
    for entry in st.session_state.history:
        st.markdown("---")
        st.subheader(f"Question: {entry['question']}")
        st.markdown(
            f"**Sources:** {entry.get('source_count', len(entry.get('sources', [])))}  "
            f"| **Analysis:** {entry.get('analysis_type', 'general').replace('_', ' ').title()}"
        )
        st.markdown("#### Answer")
        st.write(entry["answer"])

        if entry.get("recommendation"):
            st.markdown("#### Recommendation")
            st.write(entry["recommendation"])

        if entry.get("sources"):
            with st.expander("Show supporting sources"):
                for idx, source in enumerate(entry["sources"], start=1):
                    severity_confidence = source.get("severity_confidence", 0.0)
                    topics = source.get("topics", [])
                    if isinstance(topics, str):
                        topics = [topics]

                    st.markdown(
                        f"**{idx}. {source.get('heading', 'Unknown')}**  \n"
                        f"- Severity: {source.get('severity', 'N/A')} ({severity_confidence:.0%} confidence)  \n"
                        f"- Topics: {', '.join(topics)}  \n"
                        f"- Type: {source.get('type', 'Unknown')}  \n"
                        f"- Chunk ID: {source.get('chunk_id', 'N/A')}"
                    )
else:
    st.info("Ask a question to begin. If this is your first run after adding a new report, run `python build_vectorstore.py`.")

st.markdown("---")
st.caption("Run `python build_vectorstore.py` after adding a new SAP EWA report to `data/`.")

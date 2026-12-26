"""Run locally with streamlit run app.py --server.address 127.0.0.1"""
import subprocess

import streamlit as st

from ask import answer, retrieve
from generators import codex

st.set_page_config(page_title="Handbook search")
st.html("""<style>
.stMainBlockContainer {max-width: 62rem; padding-top: 3.7rem;}
.stMainBlockContainer [data-testid="stVerticalBlock"] {gap: .6rem;}
.stMainBlockContainer p, .stMainBlockContainer input {font-size: 1.15rem;}
</style>""")
st.title("Ask the sample handbook")
office = st.radio("Office", ["London", "Toronto", "Berlin"], horizontal=True)
question = st.text_input("Question", placeholder="Ask about vacation days or office hours")
st.caption("Fictional data only. Codex receives your question and one passage.")

if st.button("Ask", type="primary", disabled=not question.strip()):
    with st.spinner("Searching the selected office…"):
        passage = retrieve(office, question)
    if passage is None:
        st.info("No policy found for this office. Codex was not called.")
        st.stop()

    st.caption("Retrieved  ·  " + passage["source"])
    try:
        with st.spinner("Asking Codex for an answer and an exact quote…"):
            result = answer(question, passage, codex)
    except (subprocess.SubprocessError, OSError, ValueError):
        st.error("No verified response. Check Codex sign-in and connection, then retry.")
        st.stop()

    st.subheader(result["answer"])
    label = "Source" if result["source"] else "Inspect retrieved text"
    with st.expander(f"{label} · {passage['source']}"):
        st.write(passage["body"])

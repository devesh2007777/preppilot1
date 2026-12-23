import streamlit as st

from ask import answer, embedder
from ingest import chunks_from_pdf
from search import search_upload

st.title("Preppilot")
st.caption("upload your notes, ask questions about your notes. Every answer cites the page it came from.")

uploaded = st.file_uploader("upload your notes", type = "pdf")
if uploaded is None:
    st.info("upload a pdf to start")
    st.stop()


if st.session_state.get("file_name") != uploaded.name:
    with st.spinner("Reading and indexing your pdf"):
        cards = chunks_from_pdf(uploaded, uploaded.name)
        if not cards:
            st.error("no text found is this a scanned pdf")
            st.stop()
        emb = embedder.encode([c["text"] for c in cards], normalize_embeddings=True)
    st.session_state["file_name"] = uploaded.name
    st.session_state["cards"] = cards
    st.session_state["emb"] = emb

cards = st.session_state["cards"]
emb = st.session_state["emb"]
st.success(f"indexed {len(cards)} chunks from {uploaded.name}")


question = st.text_input("your ques", placeholder = "what is runtime polymorphism")

if st.button("ask"):
    if not question.strip():
        st.warning("type a ques first")
    else:
        with st.spinner("searching your notes.."):
            hits = search_upload(question, emb, cards)
            text, hits = answer(question, hits = hits)
        st.markdown(text)
        st.subheader("sources")
        for n, (c, score) in enumerate(hits, start = 1):
            with st.expander(f"[{n}] {c['source']}  p.{c['page']}  (score {score:.2f})"):
                st.write(c["text"])
                

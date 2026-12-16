import streamlit as st

from ask import answer

st.title("Preppilot")
st.caption("Ask questions about your notes. Every answer cites the page it came from.")

question = st.text_input("Your question", placeholder="What is runtime polymorphism?")

if st.button("ask") and question.strip():
    with st.spinner("searching your notes..."):
        text, hits = answer(question)

    st.markdown(text)

    st.subheader("sources")
    for n, (c, score) in enumerate(hits, start = 1):
        with st.expander(f"[{n}] {c['source']}  p.{c['page']}  (score {score:.2f})"):
            st.write(c["text"])
import streamlit as st

from ask_docs import MIN_SCORE, build_prompt
from embeddings import embed_chunks, top_chunks_by_meaning
from llm import ask
from retrieval import load_text, split_into_chunks

st.set_page_config(page_title="Ask the Docs")
st.title("Ask the Docs: 80's Cup Cafe")
st.caption("Answers come only from the cafe handbook (made-up sample text).")

st.sidebar.header("Try asking")
st.sidebar.write("- Is delivery free?")
st.sidebar.write("- Can I cancel my order?")
st.sidebar.write("- Can I get my money back?")
st.sidebar.write("- Do you have WiFi?")


@st.cache_resource
def load_knowledge():
    chunks = split_into_chunks(load_text("cafe_handbook.txt"))
    vectors = embed_chunks(chunks)
    return chunks, vectors


chunks, vectors = load_knowledge()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask about the cafe...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            found = top_chunks_by_meaning(question, chunks, vectors, k=3, min_score=MIN_SCORE)
            if found:
                answer = ask(build_prompt(question, found))
            else:
                answer = "I could not find anything about that in the handbook."
        st.write(answer)
        if found:
            with st.expander("Sources used"):
                for chunk in found:
                    st.write(chunk)

    st.session_state.messages.append({"role": "assistant", "content": answer})
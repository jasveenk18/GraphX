import streamlit as st
from ingestion.pdf_loader import load_pdf
from ingestion.json_loader import load_json
from ingestion.chunker import chunk_text
from graph.graph_builder import GraphBuilder
from rag.retriever import Retriever
from llm.ollama_llm import generate_answer
from utils.helpers import build_prompt

st.set_page_config(page_title="GraphMind RAG Pro")

st.title("🧠 GraphMind RAG Pro (Graph + LLM)")

uploaded_file = st.file_uploader("Upload PDF or JSON", type=["pdf", "json"])

if uploaded_file:
    if uploaded_file.name.endswith(".pdf"):
        text = load_pdf(uploaded_file)
    else:
        text = load_json(uploaded_file)

    chunks = chunk_text(text)

    st.success(f"{len(chunks)} chunks created")

    if st.button("🚀 Build Knowledge Graph"):
        builder = GraphBuilder()
        builder.build_graph(chunks)
        st.success("Graph built with entities & relationships!")

st.divider()

query = st.text_input("Ask a question")

if query:
    retriever = Retriever()
    context = retriever.retrieve(query)

    prompt = build_prompt(context, query)
    answer = generate_answer(prompt)

    st.subheader("Answer")
    st.write(answer)
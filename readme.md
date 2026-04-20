# 🧠 GraphX – Graph RAG with Neo4j + LLM

GraphX is a **Graph-based Retrieval Augmented Generation (Graph RAG)** system that transforms unstructured data (PDF/JSON) into a **knowledge graph** using Neo4j and LLMs.

---

## 🚀 Features

* 📄 Upload PDF / JSON
* ✂️ Automatic chunking
* 🧠 Entity & relationship extraction using LLM
* 🕸️ Knowledge Graph creation in Neo4j
* 🔍 Graph-based retrieval
* 🤖 Answer generation using context

---

## 🏗️ Architecture

```
PDF → Chunking → Embeddings → Entity Extraction → Neo4j Graph
                                           ↓
                                      Graph Retrieval
                                           ↓
                                      LLM Answer
```

---

## ⚙️ Tech Stack

* Python
* Streamlit
* Neo4j
* Ollama / LLM
* Embeddings

---

## 📁 Project Structure

```
graph/        → Graph building logic
ingestion/    → PDF + chunking
llm/          → embeddings + entity extraction
rag/          → retrieval
utils/        → helpers
app.py        → main app
```

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 🔗 Neo4j Setup

* Install Neo4j Desktop
* Create local database
* Update credentials in `config.py`

---

## 💡 Example

Upload a document → build graph → ask questions like:

* "What diseases are mentioned?"
* "Which companies are connected?"

---

## 🎯 Future Improvements

* Better relationship extraction
* Graph visualization UI
* Multi-document memory
* LangChain integration

---

## 👩‍💻 Author

Jasveen Kaur

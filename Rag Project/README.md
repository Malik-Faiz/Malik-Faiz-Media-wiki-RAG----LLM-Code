# 🧠 RAG System  
## Final Project – Semantic Web & Advanced Databases  

---

## 1. Project Overview

This project implements a Retrieval-Augmented Generation (RAG) system that combines:

- A structured Semantic MediaWiki ontology (knowledge base)
- Vector-based retrieval using FAISS
- LLM-based answer generation using Ollama (phi3)

The system retrieves relevant knowledge from a private MediaWiki instance and generates grounded responses using a Large Language Model.

---

## 2. Knowledge Source

The knowledge base is a private Semantic MediaWiki ontology containing structured entities such as:

- Patients  
- Radiologists  
- Radiological Reports  
- Articles and Journals  

Each page follows semantic properties (e.g., `HasName`, `HasAge`, `HasPatient`, `CreatedBy`) to ensure structured and retrievable data.

---

## 3. System Architecture

The system follows this pipeline:

1. User submits a query  
2. Query is embedded using `mxbai-embed-large`  
3. FAISS retrieves Top-K relevant pages  
4. Retrieved content is injected into a structured prompt  
5. LLM (`phi3`) generates an answer  
6. Full trace is stored in `flows.jsonl`  

---

## 4. Project Structure

project_files/
│
├── wiki_private.py # MediaWiki connection & page retrieval
├── embeddings_index.py # Embeddings + FAISS index
├── rag_pipeline.py # Retrieval + Generation logic
├── ui_notebook.py # Notebook interface
├── main.py # System initialization
└── init.py


Trace logs are stored in:

flows.jsonl


---

## 5. Retrieval Method

- Embedding model: `mxbai-embed-large:335m`
- Index: FAISS `IndexFlatL2`
- Retrieval: Top-K similarity search
- Direct title detection for exact entity queries

---

## 6. Generation Method

- LLM: `phi3:3.8b`
- Temperature: `0.0` (reduces hallucination)
- Prompt forces the model to use ONLY retrieved content
- If information is missing, the model returns:

I do not have enough information.


---

## 7. Traceability

Each query execution logs:

- Unique ID  
- Timestamp  
- User query  
- Retrieved documents  
- Similarity distances  
- Generated answer  

All logs are saved in:

flows.jsonl


This ensures full transparency and reproducibility.

---

## 8. How to Run (Jupyter)

Make sure Ollama server is running and MediaWiki is accessible.

Then run:

```python
from project_files.main import titles, documents, index
from project_files.rag_pipeline import rag
from project_files.ui_notebook import ask_question

def rag_func(query):
    return rag(query, titles, documents, index)

ask_question(rag_func)


---

9. Example Queries


Who is Patient001?

What is written in RadiologicalReport:Report002?

How many Radiologists are in the system?


---

10. Strengths
Modular architecture

Structured ontology-based knowledge base

Vector-based semantic retrieval

Grounded LLM responses

Full traceability logging


11. Limitations

Retrieval may include minor noise if similar titles exist

No hybrid (keyword + vector) retrieval

Depends on local Ollama availability
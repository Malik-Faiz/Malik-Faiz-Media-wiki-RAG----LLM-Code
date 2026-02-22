# embeddings_index.py

from ollama import Client
import os
import numpy as np
import faiss

os.environ["OLLAMA_HOST"] = "http://ollama:11434"

client = Client()

def get_embedding(text):
    vect = client.embed(
        model="mxbai-embed-large:335m",
        input=text
    )
    return np.array(vect["embeddings"][0], dtype=np.float32)

def build_index(titles, get_wikitext):
    documents = []

    for t in titles:
        wt = get_wikitext(t)
        documents.append({
            "title": t,
            "chunk_id": 0,
            "text": wt
        })

    embeddings = np.array(
        [get_embedding(doc["text"]) for doc in documents],
        dtype=np.float32
    )

    vector_dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(vector_dim)
    index.add(embeddings)

    return documents, index

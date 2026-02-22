# rag_pipeline.py
import json, uuid
from datetime import datetime
from .embeddings_index import get_embedding, client
from .wiki_private import get_wikitext

TRACE_FILE = "flows.jsonl"

def rag(query, titles, documents, index, k=3, max_context_chars=700):

    direct_title = None
    for t in titles:
        if t in query:
            direct_title = t
            break

    retrieved = []

    if direct_title:
        wt = get_wikitext(direct_title)
        text = wt[:max_context_chars]
        retrieved = [{
            "rank": 1,
            "title": direct_title,
            "chunk_id": 0,
            "distance": 0.0,
            "text": text
        }]
    else:
        query_vec = get_embedding(query).reshape(1, -1)
        distances, indices = index.search(query_vec, k)

        for i, idx in enumerate(indices[0]):
            item = documents[int(idx)]
            retrieved.append({
                "rank": i+1,
                "title": item["title"],
                "chunk_id": item["chunk_id"],
                "distance": float(distances[0][i]),
                "text": item["text"]
            })

    context = ""
    for r in retrieved:
        block = f"\n[Source: {r['title']}]\n{r['text']}\n"
        if len(context) + len(block) > max_context_chars:
            break
        context += block

    prompt = f"""
Use ONLY the text below to answer.
If answer not found, say exactly:
I do not have enough information.

Question: {query}

Text:
{context}

Answer:
""".strip()

    response = client.chat(
        model="phi3:3.8b",
        messages=[{"role": "user", "content": prompt}],
        options={"num_ctx": 1024, "num_predict": 120, "temperature": 0.0}
    )

    answer = response["message"]["content"].strip()

    trace = {
        "id": str(uuid.uuid4()),
        "time": datetime.now().isoformat(timespec="seconds"),
        "user_query": query,
        "retrieved_knowledge": [
            {
                "title": r["title"],
                "chunk_id": r["chunk_id"],
                "distance": r["distance"],
                "preview": r["text"][:200]
            }
            for r in retrieved
        ],
        "generated_answer": answer
    }

    with open(TRACE_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(trace, ensure_ascii=False) + "\n")

    return answer

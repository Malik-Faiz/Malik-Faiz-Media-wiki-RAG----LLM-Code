# ui_notebook.py

from IPython.display import display, HTML, clear_output
import json

def get_last_trace(path="flows.jsonl"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.read().strip().splitlines()
            if not lines:
                return None
            return json.loads(lines[-1])
    except:
        return None

def show_chat(question, answer, trace):
    clear_output()

    display(HTML(f"""
    <div style="font-family:Arial;max-width:900px;margin:auto">
        <div style="background:#2563eb;color:white;padding:12px;border-radius:12px;margin-bottom:10px">
            <b>You:</b><br>{question}
        </div>
        <div style="background:#111827;color:white;padding:16px;border-radius:12px;margin-bottom:20px">
            <b>AI Answer:</b><br><br>{answer}
        </div>
    </div>
    """))

    if trace and "retrieved_knowledge" in trace:
        display(HTML("<h3>🔎 Sources Used</h3>"))
        for src in trace["retrieved_knowledge"]:
            display(HTML(f"""
            <div style="background:#f3f4f6;padding:10px;border-radius:10px;margin-bottom:10px">
                <b>{src['title']}</b><br>
                Distance: {round(src['distance'],4)}<br><br>
                <code>{src['preview']}</code>
            </div>
            """))

def ask_question(rag_func):
    q = input("Ask your question: ")
    if not q:
        return
    print("⏳ Generating...\n")
    answer = rag_func(q)
    trace = get_last_trace()
    show_chat(q, answer, trace)

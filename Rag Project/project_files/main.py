# main.py

from .wiki_private import get_all_titles, wikitest, get_wikitext
from .embeddings_index import build_index
from .rag_pipeline import rag
from .ui_notebook import ask_question

titles = get_all_titles()
documents, index = build_index(titles, get_wikitext)

def rag_func(query):
    return rag(query, titles, documents, index)

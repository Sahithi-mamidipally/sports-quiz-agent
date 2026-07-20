from duckduckgo_search import DDGS
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

# Embedding model
embedding_function = SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

import os
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

embedding_function = SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Always use the same database path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "chroma_db")

client = chromadb.PersistentClient(path=DB_PATH)

# Get or create the collection
try:
    collection = client.get_collection(
        name="sports",
        embedding_function=embedding_function
    )
except:
    collection = client.create_collection(
        name="sports",
        embedding_function=embedding_function
    )

# Open Chroma database
# client = chromadb.PersistentClient(path="chroma_db")

# collection = client.get_collection(
#     name="sports",
#     embedding_function=embedding_function
# )


def retrieve_context(query):
    """
    Retrieves information from:
    1. ChromaDB
    2. DuckDuckGo
    """

    # -------------------------
    # Chroma Search
    # -------------------------
    chroma_results = collection.query(
        query_texts=[query],
        n_results=8
    )

    chroma_context = ""

    if chroma_results["documents"]:
        chroma_context = "\n".join(chroma_results["documents"][0])

    # -------------------------
    # Web Search
    # -------------------------
    web_context = ""

    try:
        with DDGS() as ddgs:

            results = list(
                ddgs.text(
                    f"{query} latest sports news",
                    max_results=5
                )
            )

            for item in results:

                title = item.get("title", "")
                body = item.get("body", "")

                web_context += f"{title}\n"
                web_context += f"{body}\n\n"

    except Exception as e:

        print("Web Search Error:", e)

    return f"""
====================
LOCAL KNOWLEDGE
====================

{chroma_context}

====================
LATEST WEB RESULTS
====================

{web_context}
"""


if __name__ == "__main__":

    context = retrieve_context("Cricket")

    print(context)
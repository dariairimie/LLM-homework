import os
from dotenv import load_dotenv
from chromadb import Client
from chromadb.config import Settings
import openai
import uuid

load_dotenv(dotenv_path="config.env")
openai.api_key = os.getenv("OPENAI_API_KEY")

BOOKS_PATH = "data/book_summaries.md"

def load_book_summaries(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = content.split("## Title: ")[1:]
    documents = []
    for chunk in raw_chunks:
        lines = chunk.strip().splitlines()
        title = lines[0].strip()
        summary = "\n".join(lines[1:]).strip()
        documents.append((title, summary))
    return documents

def get_embedding(text, model="text-embedding-3-small"):
    response = openai.embeddings.create(
        input=[text],
        model=model
    )
    return response.data[0].embedding

def store_documents_chroma(documents):
    client = Client(Settings(anonymized_telemetry=False))
    collection = client.get_or_create_collection("book_summaries")

    for title, summary in documents:
        emb = get_embedding(summary)
        doc_id = str(uuid.uuid4())
        collection.add(
            documents=[summary],
            embeddings=[emb],
            metadatas=[{"title": title}],
            ids=[doc_id]
        )
    print(f"{len(documents)} documents added in ChromaDB.")

def semantic_search(query, k=3):
    client = Client(Settings(anonymized_telemetry=False))
    collection = client.get_or_create_collection("book_summaries")

    query_emb = get_embedding(query)
    results = collection.query(
        query_embeddings=[query_emb],
        n_results=k
    )

    for i in range(len(results["documents"][0])):
        title = results["metadatas"][0][i]["title"]
        summary = results["documents"][0][i]
        print(f"\n Title: {title}\nSummary: {summary}")

if __name__ == "__main__":
    docs = load_book_summaries(BOOKS_PATH)
    store_documents_chroma(docs)

    query = input("\nEnter a question (example: A book about war and magic):\n> ")
    semantic_search(query)
import chromadb
from pathlib import Path

DB_PATH = Path("storage/chroma_db")

client = chromadb.PersistentClient(path=str(DB_PATH))

collection = client.get_or_create_collection(
    name="finsage_documents",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks, embeddings):
    if not chunks:
        raise ValueError("No chunks available to store.")

    collection.upsert(
        ids=[f"chunk_{i}" for i in range(len(chunks))],
        documents=[chunk["text"] for chunk in chunks],
        embeddings=embeddings,
        metadatas=[
            {
                "source": chunk["source"],
                "page": chunk["page"]
            }
            for chunk in chunks
        ]
    )

    return collection.count()
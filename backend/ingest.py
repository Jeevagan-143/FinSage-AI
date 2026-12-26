
from app.services.pdf_loader import load_pdfs
from app.services.chunker import create_chunks
from app.services.embeddings import generate_embeddings
from app.services.vector_store import store_chunks


def ingest_documents():
    print("1. Reading PDF files...")

    documents = load_pdfs("data")
    print(f"Extracted {len(documents)} pages.")

    print("2. Creating text chunks...")

    chunks = create_chunks(documents)
    print(f"Created {len(chunks)} chunks.")

    if not chunks:
        raise ValueError("No chunks found. Check the PDF files.")

    print("3. Generating embeddings...")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(
        texts,
        task_type="RETRIEVAL_DOCUMENT"
    )

    print("4. Saving to ChromaDB...")

    total = store_chunks(chunks, embeddings)

    print(f"Successfully stored {total} chunks!")


if __name__ == "__main__":
    ingest_documents()

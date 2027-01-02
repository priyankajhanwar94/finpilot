import chromadb

def store_chunks(chunks, embeddings, document_name,document_version, effective_date,trust_status="pending_review"):
    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings must have the same length")

    allowed_statuses = {"approved", "untrusted", "pending_review"}
    if trust_status not in allowed_statuses:
        raise ValueError("Invalid document trust status")

    client = chromadb.PersistentClient(path="chroma_db")
    collection = client.get_or_create_collection(name="banking_policies")
    ids = [f"{document_name}_page_{chunk['page_number']}_chunk_{chunk['chunk_index']}" for chunk in chunks]
    documents = [chunk["text"] for chunk in chunks]
    metadatas = [
        {
            "document_name": document_name,
            "page_number": chunk["page_number"],
            "chunk_index": chunk["chunk_index"],
            "document_version": document_version,
            "effective_date": effective_date,
            "trust_status": trust_status
        }
        for chunk in chunks
    ]
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )
    return len(ids)
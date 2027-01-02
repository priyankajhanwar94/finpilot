import chromadb
from rank_bm25 import BM25Okapi
import numpy as np

def build_bm25_index():
    
    collection = chromadb.PersistentClient(path="chroma_db").get_or_create_collection(name="banking_policies")
    data = collection.get(
                    where={"trust_status": "approved"},
                    include=["documents", "metadatas"]
            )

    documents = data["documents"]
    ids = data["ids"]
    metadatas = data["metadatas"]
    tokenized_corpus = [
            document.lower().split()
            for document in documents
        ]
    bm25 = BM25Okapi(tokenized_corpus)

    return {
            "bm25" : bm25,
            "metadatas": metadatas,
            "ids": ids,
            "documents": documents,
        }

def search_bm25(query, top_k=3):
    if not query or not query.strip():
        raise ValueError("Query cannot be empty")
    if top_k < 1:
        raise ValueError("top_k must be greater than 0")
    index_data = build_bm25_index()
    if not index_data["documents"]:
        return []
    tokenized_query = query.lower().split()
    bm25 = index_data["bm25"]
    scores = bm25.get_scores(tokenized_query)
    top_k_indices = np.argsort(scores)[::-1][:top_k]
    if len(top_k_indices) == 0 or scores[top_k_indices[0]] == 0:
        return []

    results = []
    for idx in top_k_indices:   
        results.append({
            "id": index_data["ids"][idx],
            "document": index_data["documents"][idx],
            "metadata": index_data["metadatas"][idx],
            "score": scores[idx]
        })
    return results

if __name__ == "__main__":
    results = search_bm25("payment pending 48 hours", top_k=3)

    for result in results:
        print("\nID:", result["id"])
        print("Score:", result["score"])
        print("Metadata:", result["metadata"])
        print("Document:", result["document"])
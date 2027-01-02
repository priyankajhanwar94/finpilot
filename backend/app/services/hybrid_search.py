from app.services.bm25_search import search_bm25
from app.services.search_dense import search_dense

def reciprocal_rank_fusion(bm25_results, dense_results, k=60):
    combined_scores = {}

    for rank, bm25_item in enumerate(bm25_results, start=1):
        doc_id = bm25_item["id"]

        combined_scores[doc_id] = {
            "id": doc_id,
            "score": 1 / (k + rank),
            "metadata": bm25_item["metadata"],
            "document": bm25_item["document"]
        }

    for rank, dense_item in enumerate(dense_results, start=1):
        doc_id = dense_item["id"]
        score = 1 / (k + rank)

        if doc_id in combined_scores:
            combined_scores[doc_id]["score"] += score
        else:
            combined_scores[doc_id] = {
                "id": doc_id,
                "score": score,
                "metadata": dense_item["metadata"],
                "document": dense_item["document"]
            }

    return sorted(
        combined_scores.values(),
        key=lambda item: item["score"],
        reverse=True
    )

def hybrid_search(query: str, top_k: int = 3):
    bm25_results = search_bm25(query, top_k)
    dense_results = search_dense(query, top_k)

    fused_results = reciprocal_rank_fusion(
        bm25_results, dense_results
    )

    return fused_results[:top_k]

if __name__ == "__main__":
    top_k = 3
    query = "What is the NEFT payment processing procedure, and how should pending payments be investigated?"
    results = hybrid_search(query, top_k)

    print(results)
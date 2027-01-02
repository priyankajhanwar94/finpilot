from app.services.hybrid_search import hybrid_search
from sentence_transformers import CrossEncoder

model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank_results(query, results, top_k=3):
    if not results:
        return []

    pairs = [
        [query, result["document"]]
        for result in results
    ]

    scores = model.predict(pairs)

    reranked_results = []

    for result, score in zip(results, scores):
        item = result.copy()
        item["cross_encoder_score"] = float(score)
        reranked_results.append(item)

    reranked_results.sort(
        key=lambda item: item["cross_encoder_score"],
        reverse=True
    )

    reranked_results = [
        item for item in reranked_results
        if item["cross_encoder_score"] >= 0.0
    ]

    return reranked_results[:top_k]

if __name__ == "__main__":
    top_k = 3
    query = "When should delayed payments be investigated?"

    results = hybrid_search(query, top_k)
    reranked_results = rerank_results(query, results, top_k)

    from rich.pretty import pprint
    pprint(reranked_results)
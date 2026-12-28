import chromadb
from app.services.embedding_service import generate_embeddings

def search_dense(query: str, top_k: int = 3):
    if not query.strip():
        raise ValueError("Invalid query")

    if top_k <= 0:
        raise ValueError("Invalid top_k")

    query_embedding = generate_embeddings([query])

    collection = chromadb.PersistentClient(path="chroma_db").get_or_create_collection(name="banking_policies")
    results =  collection.query(
                            n_results=top_k,
                            include=["documents", "metadatas", "distances"],
                            query_embeddings= query_embedding
                        )
    output =[]
    for i in range(len(results["ids"][0])):
        output.append({
            "id": results["ids"][0][i],
            "document": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return output

if __name__ == "__main__":
    results = search_dense("When should delayed payments be investigated?")

    for result in results:
        print(result)
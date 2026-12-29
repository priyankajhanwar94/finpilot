import chromadb
from app.services.embedding_service import generate_embeddings
from rich.pretty import pprint

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection(name="multilingual_test")

queries = [
    {
        "language": "English",
        "text": "When should delayed payments be investigated?"
    },
    {
        "language": "Hindi",
        "text": "विलंबित भुगतान की जांच कब करनी चाहिए?"
    },
    {
        "language": "Arabic",
        "text": "متى يجب التحقيق في المدفوعات المتأخرة؟"
    }
]

for query in queries:
    query_embedding = generate_embeddings([query["text"]])

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=3,
        include=["documents", "metadatas", "distances"]
    )

    print(f"\nQuery language: {query['language']}")
    print(f"Question: {query['text']}")

    output = []

    for i in range(len(results["ids"][0])):
        metadata = results["metadatas"][0][i]
        if metadata["language"] == query["language"]:
            continue
        output.append({
            "document_language": metadata["language"],
            "document": results["documents"][0][i],
            "distance": results["distances"][0][i]
        })
    print(f"\nCross-language query: {query['language']}")
    pprint(output)
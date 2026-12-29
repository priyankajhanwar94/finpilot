import chromadb
from app.services.embedding_service import generate_embeddings

documents = [
    {
        "language": "English",
        "text": "A payment pending for more than 48 hours must be flagged for investigation."
    },
    {
        "language": "Hindi",
        "text": "48 घंटे से अधिक समय तक लंबित भुगतान को जांच के लिए चिह्नित किया जाना चाहिए।"
    },
    {
        "language": "Arabic",
        "text": "يجب وضع علامة على المدفوعات المعلقة لأكثر من 48 ساعة للتحقيق فيها."
    }
]

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="multilingual_test",
    metadata={"hnsw:space": "cosine"}
)

texts = [item["text"] for item in documents]
embeddings = generate_embeddings(texts)

collection.upsert(
    ids=["english_policy", "hindi_policy", "arabic_policy"],
    documents=texts,
    embeddings=embeddings,
    metadatas=[{"language": item["language"]} for item in documents]
)

print("Stored documents:", collection.count())
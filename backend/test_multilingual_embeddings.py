from app.services.embedding_service import generate_embeddings

documents = [
    "A payment pending for more than 48 hours must be flagged for investigation.",
    "48 घंटे से अधिक समय तक लंबित भुगतान को जांच के लिए चिह्नित किया जाना चाहिए।",
    "يجب وضع علامة على المدفوعات المعلقة لأكثر من 48 ساعة للتحقيق فيها."
]

embeddings = generate_embeddings(documents)

print("Documents:", len(documents))
print("Embeddings:", len(embeddings))
print("Dimensions:", [len(embedding) for embedding in embeddings])
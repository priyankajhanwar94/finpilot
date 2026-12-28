from google import genai
from app.core.config import settings

def generate_embeddings(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []

    for text in texts:
        if not isinstance(text, str):
            raise ValueError("Invalid input")
        if not text.strip():
            raise ValueError("Input text is empty")

    client = genai.Client(api_key=settings["API_KEY"])

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts
    )

    return [embedding.values for embedding in response.embeddings]
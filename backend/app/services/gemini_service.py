# Communicate with Gemini

from google import genai
from app.core.config import settings

client = genai.Client(
    api_key=settings["API_KEY"]
)

def generate_response(prompt: str) -> str:
    response = client.models.generate_content(
        model=settings["MODEL_NAME"],
        contents=prompt
    )

    return response.text

# Read API key and model configuration

import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

settings = {
    "API_KEY": API_KEY,
    "MODEL_NAME": MODEL_NAME
}

import os
from dotenv import load_dotenv

load_dotenv()

# We will use the google-genai SDK
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("WARNING: GEMINI_API_KEY is not set. Please set it in your environment or .env file.")

MODEL_NAME = os.getenv("MODEL_NAME", "gemini-flash-latest")

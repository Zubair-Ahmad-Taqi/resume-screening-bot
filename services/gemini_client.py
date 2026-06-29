# services/gemini_client.py
import os
import google.generativeai as genai
from google.oauth2 import service_account

# Path to Google Service Account JSON
GOOGLE_CREDENTIALS_PATH = os.path.join(os.path.dirname(__file__), "..", "google_credentials.json")
GEMINI_MODEL = "gemini-1.5-flash"

def initialize_gemini_client():
    """Initialize Gemini model with service account credentials."""
    credentials = service_account.Credentials.from_service_account_file(
        GOOGLE_CREDENTIALS_PATH,
        scopes=["https://www.googleapis.com/auth/generative-language"]
    )
    genai.configure(credentials=credentials)
    return genai.GenerativeModel(GEMINI_MODEL)

def get_gemini_response(model, prompt: str) -> str:
    """Generate text response from Gemini."""
    generation_config = genai.types.GenerationConfig(
        temperature=0.2,
        top_p=0.8,
        top_k=40,
        max_output_tokens=1024
    )
    response = model.generate_content(prompt, generation_config=generation_config)
    return response.text.strip()

import google.generativeai as genai
from config.settings import settings

def configure_gemini():
    if not settings.GEMINI_API_KEY or settings.GEMINI_API_KEY == "your_key_here":
        raise ValueError("GEMINI_API_KEY is not set correctly in .env file")
        
    genai.configure(api_key=settings.GEMINI_API_KEY)

# Generation config for resumes
generation_config = {
  "temperature": 0.2, # Keep it low to prevent hallucinations
  "top_p": 0.95,
  "top_k": 40,
  "max_output_tokens": 4096,
}

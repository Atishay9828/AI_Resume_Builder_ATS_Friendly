import time
import google.generativeai as genai
from config.gemini_config import configure_gemini, generation_config

# Model fallback chain (2.5 minimum, with 2.0 as emergency fallback)
MODEL_CHAIN = [
    "models/gemini-2.5-flash",
    "models/gemini-2.0-flash",
]

class GeminiClient:
    def __init__(self):
        configure_gemini()
        self.models = [genai.GenerativeModel(m, generation_config=generation_config) for m in MODEL_CHAIN]

    def _call_with_fallback(self, prompt: str) -> str:

        for model in self.models:
            retries = 3
            for attempt in range(retries):
                try:
                    response = model.generate_content(prompt)
                    return response.text
                    
                except Exception as e:
                    if "429" in str(e):
                        wait = (2 ** attempt) + random.uniform(0, 1)
                        print(f"[Rate limit] retrying in {wait:.2f}s")
                        time.sleep(wait)
                        continue
                    else:
                        raise e

        raise Exception("All Gemini models failed.")

    def generate_resume(self, prompt: str) -> str:
        """Sends the resume generation prompt to Gemini"""
        return self._call_with_fallback(prompt)

    def extract_keywords(self, prompt: str) -> str:
        """Sends job description for keyword extraction"""
        return self._call_with_fallback(prompt)

    def generate_cover_letter(self, prompt: str) -> str:
        """Sends cover letter generation prompt"""
        return self._call_with_fallback(prompt)

gemini_client = GeminiClient()


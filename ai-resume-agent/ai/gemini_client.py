import time
import random
import google.generativeai as genai
from config.gemini_config import configure_gemini, generation_config

# Model fallback chain (User requested 2.5 minimum, try pro first)
MODEL_CHAIN = [
    "models/gemini-2.5-pro",
    "models/gemini-2.5-flash",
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
                    # DEBUG: Print finish reason to see why it stops
                    try:
                        reason = response.candidates[0].finish_reason
                        print(f"  [DEBUG] Gemini Finish Reason: {reason}")
                    except Exception as e:
                        print(f"  [DEBUG] Failed to get finish reason: {e}")
                    return response.text
                    
                except Exception as e:
                    if "429" in str(e) or "quota" in str(e).lower():
                        wait = (2 ** attempt) + random.uniform(0, 1)
                        print(f"  [Rate limit] Retrying {model.model_name} in {wait:.2f}s...")
                        time.sleep(wait)
                        continue
                    else:
                        raise e

        raise Exception("All Gemini models failed due to rate limits.")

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


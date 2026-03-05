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
        """Try each model in the chain. On rate limit, try next model or retry after delay."""
        for i, model in enumerate(self.models):
            try:
                response = model.generate_content(prompt)
                return response.text
            except Exception as e:
                error_str = str(e)
                if "429" in error_str or "quota" in error_str.lower():
                    print(f"  [Rate limit hit on {MODEL_CHAIN[i]}]")
                    if i < len(self.models) - 1:
                        print(f"  [Falling back to {MODEL_CHAIN[i+1]}...]")
                        continue
                    else:
                        print(f"  [All models rate-limited. Retrying in 60s...]")
                        time.sleep(60)
                        response = model.generate_content(prompt)
                        return response.text
                else:
                    raise e
        raise Exception("All models failed.")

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


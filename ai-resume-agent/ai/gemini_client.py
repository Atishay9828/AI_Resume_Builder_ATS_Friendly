import google.generativeai as genai
from config.gemini_config import configure_gemini, generation_config

class GeminiClient:
    def __init__(self):
        configure_gemini()
        # Use gemini-1.5-pro or gemini-pro
        self.model = genai.GenerativeModel("gemini-1.5-pro", generation_config=generation_config)

    def generate_resume(self, prompt: str) -> str:
        """Sends the resume generation prompt to Gemini"""
        response = self.model.generate_content(prompt)
        return response.text

    def extract_keywords(self, prompt: str) -> str:
        """Sends job description for keyword extraction"""
        response = self.model.generate_content(prompt)
        return response.text

    def generate_cover_letter(self, prompt: str) -> str:
        """Sends cover letter generation prompt"""
        response = self.model.generate_content(prompt)
        return response.text

gemini_client = GeminiClient()

import json
from ai.gemini_client import gemini_client
import os

class JobParser:
    def __init__(self):
        # Load the prompt template
        prompt_path = os.path.join("prompts", "keyword_extraction_prompt.txt")
        with open(prompt_path, "r") as f:
            self.prompt_template = f.read()

    def parse(self, job_description: str) -> dict:
        """Parses job description into structured criteria using Gemini"""
        prompt = self.prompt_template.replace("{job_description}", job_description)
        raw_response = gemini_client.extract_keywords(prompt)
        
        # Clean up the output to ensure valid JSON (remove markdown block backticks if present)
        clean_json = raw_response.replace("```json", "").replace("```", "").strip()
        
        try:
            return json.loads(clean_json)
        except json.JSONDecodeError:
            print(f"Failed to parse JSON from Gemini. Raw response:\n{raw_response}")
            return {
                "role_title": "",
                "experience_level": "",
                "required_skills": [],
                "preferred_skills": [],
                "responsibilities": []
            }

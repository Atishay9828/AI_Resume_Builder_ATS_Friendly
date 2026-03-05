import os
import json
from ai.gemini_client import gemini_client

class ResumeBuilder:
    def __init__(self):
        prompt_path = os.path.join("prompts", "resume_generation_prompt.txt")
        with open(prompt_path, "r") as f:
            self.prompt_template = f.read()

    def build_resume(self, job_description: str, profile_data: dict, match_data: dict) -> str:
        """
        Construct the resume using the master profile and the job description.
        Feeds everything into Gemini to rewrite it properly.
        """
        # We can construct a tailored subset of the profile here, but for simplicity
        # we pass the whole profile and let the AI extract what's relevant, with strict
        # instructions not to hallucinate.
        
        profile_string = json.dumps(profile_data, indent=2)
        
        prompt = self.prompt_template.replace("{job_description}", job_description)
        prompt = prompt.replace("{profile_data}", profile_string)
        
        return gemini_client.generate_resume(prompt)

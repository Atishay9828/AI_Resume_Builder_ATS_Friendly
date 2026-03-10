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
        profile_string = json.dumps(profile_data, indent=2)
        
        # Build the project order string from match_data
        project_order = match_data.get("project_order", [])
        project_order_str = ", ".join(f"{i+1}. {name}" for i, name in enumerate(project_order)) if project_order else "Use default order from profile"
        
        prompt = self.prompt_template.replace("{job_description}", job_description)
        prompt = prompt.replace("{profile_data}", profile_string)
        prompt = prompt.replace("{project_order}", project_order_str)
        
        return gemini_client.generate_resume(prompt)

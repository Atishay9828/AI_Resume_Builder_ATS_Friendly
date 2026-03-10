import os
import uuid
import json
from core.profile_loader import ProfileLoader
from core.profile_compressor import ProfileCompressor
from utils.pdf_exporter import PDFExporter
from ai.gemini_client import gemini_client
from utils.logger import logger

class CoverLetterService:
    def __init__(self):
        self.profile_loader = ProfileLoader()
        self.profile_compressor = ProfileCompressor()
        self.pdf_exporter = PDFExporter()

    def generate_cover_letter(self, job_description: str, request_id: str = None, resume_analysis: dict = None) -> dict:
        if not request_id:
            request_id = str(uuid.uuid4())[:8]
            
        logger.info(f"[{request_id}] Starting cover letter generation.")
        
        # 1. Load Profile
        logger.info(f"[{request_id}] Loading master profile...")
        profile_data = self.profile_loader.load()
        if not profile_data:
            logger.error(f"[{request_id}] Master profile could not be loaded for cover letter.")
            raise ValueError("Master profile not found or invalid.")

        # 2. Compress profile for token efficiency
        logger.info(f"[{request_id}] Compressing profile for token efficiency...")
        compressed_profile = self.profile_compressor.compress(profile_data)

        # 3. Load prompt and inject job description, profile, and date 
        logger.info(f"[{request_id}] Generating cover letter with Gemini...")
        prompt_path = os.path.join("prompts", "cover_letter_prompt.txt")
        with open(prompt_path, "r") as f:
            cover_letter_prompt = f.read()
            
        from datetime import datetime
        current_date_str = datetime.now().strftime("%B %d, %Y")
        
        prompt = cover_letter_prompt.replace("{job_description}", job_description)
        prompt = prompt.replace("{compressed_profile}", compressed_profile)
        prompt = prompt.replace("{current_date}", current_date_str)
        
        # Inject prioritized projects
        prioritized_projects = "None available"
        if resume_analysis and "project_order" in resume_analysis:
            project_list = resume_analysis.get("project_order", [])
            if project_list:
                prioritized_projects = ", ".join(project_list[:2])
        prompt = prompt.replace("{prioritized_projects}", prioritized_projects)
        
        cover_letter_text = gemini_client.generate_cover_letter(prompt)

        # 4. Export PDF
        logger.info(f"[{request_id}] Exporting cover letter document...")
        filename = f"cover_letter_{request_id}.pdf"
        
        # Need to ensure the output directory for cover letters exists
        output_path = self.pdf_exporter.export(cover_letter_text, filename, sub_dir="cover_letters")

        return {
            "status": "success",
            "pdf_path": output_path,
        }

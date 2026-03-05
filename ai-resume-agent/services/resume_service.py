import uuid
from core.profile_loader import ProfileLoader
from core.job_parser import JobParser
from core.keyword_matcher import KeywordMatcher
from core.resume_builder import ResumeBuilder
from services.ats_optimizer import ATSOptimizer
from utils.pdf_exporter import PDFExporter
from utils.logger import logger

class ResumeService:
    def __init__(self):
        self.profile_loader = ProfileLoader()
        self.job_parser = JobParser()
        self.keyword_matcher = KeywordMatcher()
        self.resume_builder = ResumeBuilder()
        self.ats_optimizer = ATSOptimizer()
        self.pdf_exporter = PDFExporter()

    def generate_tailored_resume(self, job_description: str) -> dict:
        request_id = str(uuid.uuid4())[:8]
        logger.info(f"[{request_id}] Starting resume generation pipeline.")
        
        # 1. Load Profile
        logger.info(f"[{request_id}] Loading master profile...")
        profile_data = self.profile_loader.load()
        if not profile_data:
            logger.error(f"[{request_id}] Master profile could not be loaded.")
            raise ValueError("Master profile not found or invalid.")

        # 2. Parse Job Description
        logger.info(f"[{request_id}] Parsing job description...")
        job_criteria = self.job_parser.parse(job_description)

        # 3. Match Skills
        logger.info(f"[{request_id}] Matching keywords...")
        match_data = self.keyword_matcher.match(job_criteria, profile_data)
        logger.info(f"[{request_id}] Match Score: {match_data.get('match_score')}%")

        # 4. Build Initial Resume Structure with Gemini
        logger.info(f"[{request_id}] Generating tailored resume with AI...")
        raw_resume = self.resume_builder.build_resume(job_description, profile_data, match_data)

        # 5. Optimize for ATS Formatting
        logger.info(f"[{request_id}] Applying ATS formatting rules...")
        optimized_resume = self.ats_optimizer.optimize(raw_resume)

        # 6. Export PDF
        logger.info(f"[{request_id}] Exporting final document...")
        filename = f"resume_{request_id}.pdf"
        output_path = self.pdf_exporter.export(optimized_resume, filename)

        return {
            "status": "success",
            "pdf_path": output_path,
            "match_score": match_data.get("match_score"),
            "missing_keywords": match_data.get("missing_skills"),
            "job_title_detected": job_criteria.get("role_title")
        }

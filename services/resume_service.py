import os
import uuid
import json
import re
from core.profile_loader import ProfileLoader
from core.profile_compressor import ProfileCompressor
from core.skill_graph import match_skills, extract_all_profile_skills
from services.post_processor import PostProcessor
from services.ats_optimizer import ATSOptimizer
from utils.pdf_exporter import PDFExporter
from ai.gemini_client import gemini_client
from utils.logger import logger

class ResumeService:
    def __init__(self):
        self.profile_loader = ProfileLoader()
        self.profile_compressor = ProfileCompressor()
        self.post_processor = PostProcessor()
        self.ats_optimizer = ATSOptimizer()
        self.pdf_exporter = PDFExporter()
        
        # Load unified prompt
        prompt_path = os.path.join("prompts", "unified_prompt.txt")
        with open(prompt_path, "r") as f:
            self.unified_prompt = f.read()

    def generate_tailored_resume(self, job_description: str, job_title: str = "") -> dict:
        request_id = str(uuid.uuid4())[:8]
        logger.info(f"[{request_id}] Starting resume generation pipeline.")
        
        # 1. Load Profile
        logger.info(f"[{request_id}] Loading master profile...")
        profile_data = self.profile_loader.load()
        if not profile_data:
            logger.error(f"[{request_id}] Master profile could not be loaded.")
            raise ValueError("Master profile not found or invalid.")

        # 2. Compress profile for token efficiency
        logger.info(f"[{request_id}] Compressing profile for token efficiency...")
        compressed_profile = self.profile_compressor.compress(profile_data)

        # 3. Single Gemini call — keywords + matching + resume generation
        logger.info(f"[{request_id}] Generating resume with single AI call...")
        prompt = self.unified_prompt.replace("{job_description}", job_description)
        prompt = prompt.replace("{compressed_profile}", compressed_profile)
        
        raw_response = gemini_client.generate_resume(prompt)
        
        # DEBUG: Print the exact text received from Gemini
        print("\n" + "!"*50)
        print("RAW GEMINI RESPONSE (START)")
        print("!"*50)
        print(raw_response)
        print("\n" + "!"*50)
        print("RAW GEMINI RESPONSE (END)")
        print("!"*50 + "\n")

        # 4. Parse the structured response
        logger.info(f"[{request_id}] Parsing AI response...")
        analysis, resume_text = self._parse_response(raw_response)
        
        logger.info(f"[{request_id}] LLM Match Score: {analysis.get('match_score', 'N/A')}%")

        # 4b. Enrich with Skill Knowledge Graph
        logger.info(f"[{request_id}] Running Skill Knowledge Graph matching...")
        job_skills = analysis.get("required_skills", []) + analysis.get("preferred_skills", [])
        resume_skills = extract_all_profile_skills(profile_data)
        graph_result = match_skills(job_skills, resume_skills)

        # Merge graph results into analysis (graph is more accurate than LLM literal matching)
        enhanced_matched = list(set(
            graph_result["direct_matches"] + 
            [gm["job_skill"] for gm in graph_result["graph_matches"]]
        ))
        enhanced_missing = graph_result["unmatched"]
        enhanced_score = graph_result["match_score"]

        logger.info(f"[{request_id}] Graph-Enhanced Score: {enhanced_score}% "
                   f"(Direct: {len(graph_result['direct_matches'])}, "
                   f"Graph: {len(graph_result['graph_matches'])}, "
                   f"Missing: {len(enhanced_missing)})")
        
        for gm in graph_result["graph_matches"]:
            logger.info(f"[{request_id}]   Graph match: '{gm['job_skill']}' ← '{gm['resume_skill']}' (weight: {gm['weight']})")

        # 5. Apply Post Processing (Injects data without LLM overhead)
        logger.info(f"[{request_id}] Injecting static profile data (LinkedIn, Links, etc.)...")
        processed_resume = self.post_processor.process(resume_text, profile_data, "atishay9828", job_title)

        # 6. Optimize for ATS formatting
        logger.info(f"[{request_id}] Applying ATS formatting rules...")
        optimized_resume = self.ats_optimizer.optimize(processed_resume)

        # 7. Export PDF
        logger.info(f"[{request_id}] Exporting final document...")
        filename = f"resume_{request_id}.pdf"
        output_path = self.pdf_exporter.export(optimized_resume, filename)

        return {
            "status": "success",
            "pdf_path": output_path,
            "match_score": enhanced_score,
            "matched_keywords": enhanced_matched,
            "missing_keywords": enhanced_missing,
            "graph_matches": graph_result["graph_matches"],
            "project_order": analysis.get("project_order", []),
            "job_title_detected": analysis.get("role_title", "Unknown"),
            "api_calls_used": 1
        }
    
    def _parse_response(self, raw_response: str) -> tuple:
        """Parse the structured response from the unified Gemini call."""
        analysis = {}
        resume_text = ""
        
        # Extract analysis JSON
        analysis_match = re.search(
            r'===ANALYSIS_START===\s*(.*?)\s*===ANALYSIS_END===',
            raw_response,
            re.DOTALL
        )
        if analysis_match:
            try:
                json_str = analysis_match.group(1).strip()
                # Clean any markdown code fences from JSON
                json_str = re.sub(r'^```(?:json)?\s*\n?', '', json_str)
                json_str = re.sub(r'\n?```\s*$', '', json_str)
                analysis = json.loads(json_str)
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse analysis JSON: {e}")
        
        # Extract resume markdown
        resume_match = re.search(
            r'===RESUME_START===\s*(.*?)\s*===RESUME_END===',
            raw_response,
            re.DOTALL
        )
        if resume_match:
            resume_text = resume_match.group(1).strip()
        else:
            # Fallback: if markers not found, use everything after analysis
            if analysis_match:
                resume_text = raw_response[analysis_match.end():].strip()
            else:
                resume_text = raw_response
        
        return analysis, resume_text


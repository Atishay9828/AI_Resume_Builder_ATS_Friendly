import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from services.resume_service import ResumeService
from services.cover_letter_service import CoverLetterService
from utils.logger import logger

app = FastAPI(title="AI Resume Tailoring Engine", version="1.0")
resume_service = ResumeService()
cover_letter_service = CoverLetterService()

class GenerateRequest(BaseModel):
    job_description: str
    job_title: str = ""

@app.post("/generate-resume")
def generate_resume(request: GenerateRequest):
    logger.info("Received /generate-resume request")
    
    if not request.job_description.strip():
        raise HTTPException(status_code=400, detail="job_description cannot be empty")
        
    try:
        # Generate Resume
        resume_result = resume_service.generate_tailored_resume(request.job_description, request.job_title)
        
        # Extract request_id from resume PDF path if possible, else generate new
        resume_pdf_path = resume_result.get("pdf_path", "")
        request_id = None
        if resume_pdf_path:
            # Assuming format resume_{request_id}.pdf
            import re
            match = re.search(r"resume_(.*?)\.pdf", resume_pdf_path)
            if match:
                request_id = match.group(1)
        
        # Generate Cover Letter
        cover_letter_result = cover_letter_service.generate_cover_letter(
            job_description=request.job_description, 
            request_id=request_id,
            resume_analysis=resume_result
        )
        
        # Merge Results
        resume_result["cover_letter_pdf"] = cover_letter_result.get("pdf_path", "")
        resume_result["api_calls_used"] = resume_result.get("api_calls_used", 0) + 1
        
        return resume_result
    except Exception as e:
        logger.error(f"Failed to generate documents: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Make sure we're in the project root relative to this file
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from services.resume_service import ResumeService
from utils.logger import logger

app = FastAPI(title="AI Resume Tailoring Engine", version="1.0")
resume_service = ResumeService()

class GenerateRequest(BaseModel):
    job_description: str
    job_title: str = ""

@app.post("/generate-resume")
def generate_resume(request: GenerateRequest):
    logger.info("Received /generate-resume request")
    
    if not request.job_description.strip():
        raise HTTPException(status_code=400, detail="job_description cannot be empty")
        
    try:
        result = resume_service.generate_tailored_resume(request.job_description, request.job_title)
        return result
    except Exception as e:
        logger.error(f"Failed to generate resume: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Make sure we're in the project root relative to this file
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)

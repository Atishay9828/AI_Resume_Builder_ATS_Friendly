import asyncio
import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.resume_service import ResumeService

def run_tests():
    service = ResumeService()
    
    test_jobs = {
        "Software Engineer": """
            We are looking for a Backend Software Engineer with experience in Python, FastAPI, and cloud platforms like AWS.
            You will build and maintain APIs, work with databases like PostgreSQL, and collaborate with cross-functional teams.
            Requirements: 1+ years experience in Python backend development. Familiarity with Git, Docker, and Linux.
        """,
        "Data Analyst": """
            Looking for a Data Analyst to join our team. Must have strong SQL skills and experience with Python (Pandas).
            Experience with data visualization tools is a plus. Expected to analyze datasets and provide actionable insights.
        """,
        "AI Engineer": """
            AI Engineer needed to build generative AI solutions. Must have experience with Python, LLMs (Gemini/OpenAI), 
            and building API services. 
        """
    }

    for role, description in test_jobs.items():
        print(f"\n{'='*50}")
        print(f"Testing generation for: {role}")
        print(f"{'='*50}")
        try:
            result = service.generate_tailored_resume(description)
            print(f"Status: {result['status']}")
            print(f"Match Score: {result['match_score']}%")
            print(f"Missing Keywords: {result['missing_keywords']}")
            print(f"PDF Output: {result['pdf_path']}")
        except Exception as e:
            print(f"Failed for {role}: {e}")

if __name__ == "__main__":
    run_tests()

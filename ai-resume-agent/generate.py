import argparse
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.resume_service import ResumeService

def main():
    parser = argparse.ArgumentParser(description="Generate an ATS-optimized resume for a specific job.")
    parser.add_argument("job_file", help="Path to a text file containing the job description")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.job_file):
        print(f"Error: Could not find job description file at '{args.job_file}'")
        sys.exit(1)
        
    with open(args.job_file, "r", encoding="utf-8") as f:
        job_description = f.read().strip()
        
    if not job_description:
        print("Error: Job description file is empty.")
        sys.exit(1)
        
    print(f"Initializing Resume Generation...")
    service = ResumeService()
    
    try:
        result = service.generate_tailored_resume(job_description)
        
        # Print ATS Match Report
        print("\n" + "="*55)
        print("          RESUME GENERATION COMPLETE")
        print("="*55)
        print(f"  Status:        {result['status']}")
        print(f"  Role Detected: {result['job_title_detected']}")
        print(f"  Output File:   {result['pdf_path']}")
        print(f"  API Calls:     {result.get('api_calls_used', 'N/A')} (optimized)")
        print("="*55)
        
        print("\n" + "-"*55)
        print("          ATS MATCH SCORE REPORT")
        print("-"*55)
        
        score = result['match_score']
        print(f"\n  ATS Match Score: {score}%")
        
        # Visual bar
        filled = int(score / 100 * 30)
        bar = "█" * filled + "░" * (30 - filled)
        print(f"  [{bar}]")
        
        print(f"\n  Matched Keywords ({len(result.get('matched_keywords', []))}):")
        for kw in result.get('matched_keywords', []):
            print(f"    ✓ {kw}")
        
        print(f"\n  Missing Keywords ({len(result.get('missing_keywords', []))}):")
        for kw in result.get('missing_keywords', []):
            print(f"    ✗ {kw}")
            
        print(f"\n  Project Relevance Order:")
        for i, proj in enumerate(result.get('project_order', []), 1):
            print(f"    {i}. {proj}")
        
        print("\n" + "-"*55)
        
        # Save score report alongside the resume
        report_path = result['pdf_path'].replace('.pdf', '_ats_report.txt').replace('.md', '_ats_report.txt')
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(f"ATS MATCH SCORE REPORT\n")
            f.write(f"{'='*40}\n")
            f.write(f"Role: {result['job_title_detected']}\n")
            f.write(f"Match Score: {score}%\n\n")
            f.write(f"Matched Keywords:\n")
            for kw in result.get('matched_keywords', []):
                f.write(f"  ✓ {kw}\n")
            f.write(f"\nMissing Keywords:\n")
            for kw in result.get('missing_keywords', []):
                f.write(f"  ✗ {kw}\n")
            f.write(f"\nProject Order (by relevance):\n")
            for i, proj in enumerate(result.get('project_order', []), 1):
                f.write(f"  {i}. {proj}\n")
        print(f"  Score report saved: {report_path}\n")
        
    except Exception as e:
        print(f"Failed to generate resume: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

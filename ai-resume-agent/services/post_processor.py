import re

class PostProcessor:
    def process(self, markdown_resume: str, profile_data: dict, linkedin_username: str, job_title: str = "") -> str:
        """
        Enhances the AI's markdown output with structured profile data and HTML wrappers
        to ensure visual appeal and proper page breaking, without increasing LLM prompt context length.
        """
        
        # 1. Inject Header (Name and Contact Info) Explicitly
        info = profile_data.get("personal_info", {})
        name = info.get("name", "Name Missing")
        email = info.get("email", "")
        phone = info.get("phone", "")
        location = info.get("location", "")
        
        # Strip any AI-generated header junk before ## SUMMARY to prevent duplication
        summary_idx = markdown_resume.find("## SUMMARY")
        if summary_idx != -1:
            markdown_resume = markdown_resume[summary_idx:]
            
        contact_parts = []
        if location: contact_parts.append(location)
        if phone: contact_parts.append(phone)
        if email: contact_parts.append(email)
        contact_parts.append(f"[LinkedIn](https://linkedin.com/in/{linkedin_username})")
        
        contact_line = " | ".join(contact_parts)
        
        job_title_html = f"<div style=\"text-align: center; font-size: 14pt; font-weight: 600; margin-top: -8px; margin-bottom: 8px; color: #333;\">{job_title}</div>\n\n" if job_title else ""
        header_markdown = f"# {name}\n\n{job_title_html}<div class=\"header-contact\" markdown=\"1\">\n{contact_line}\n</div>\n\n"
        markdown_resume = header_markdown + markdown_resume

        # 2. Format Education Section
        # Replace the AI's education block with our strict layout
        edu_match = re.search(r'(##\s*Education).*?(?=##|$)', markdown_resume, re.DOTALL | re.IGNORECASE)
        if edu_match:
            edu_html = "## Education\n\n"
            for edu in profile_data.get("education", []):
                degree = edu.get("degree", "")
                uni = edu.get("university", "")
                cgpa = edu.get("cgpa", edu.get("percentage", ""))
                date = edu.get("year", "")
                coursework = ", ".join(edu.get("coursework", []))
                
                # Clean compact format without bolding, relying on nl2br for single line breaks
                edu_html += f"<div class=\"section\" markdown=\"1\">\n"
                edu_html += f"{degree} <span style=\"float: right;\">{date}</span>\n"
                edu_html += f"{uni}\n"
                
                if cgpa:
                    label = "Percentage:" if "%" in cgpa else "CGPA:"
                    edu_html += f"{label} {cgpa}\n"
                    
                if coursework:
                    edu_html += f"Coursework: {coursework}\n"
                    
                edu_html += f"</div>\n\n"
                
            markdown_resume = markdown_resume[:edu_match.start()] + edu_html + markdown_resume[edu_match.end():]

        return markdown_resume

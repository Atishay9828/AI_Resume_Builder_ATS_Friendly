import re


class ATSOptimizer:
    def optimize(self, markdown_resume: str) -> str:

        # Remove code fences
        markdown_resume = re.sub(r'^```(?:markdown)?\s*\n?', '', markdown_resume)
        markdown_resume = re.sub(r'\n?```\s*$', '', markdown_resume)

        # Remove emojis
        emoji_pattern = re.compile(
            "["
            "\U0001F600-\U0001F64F"
            "\U0001F300-\U0001F5FF"
            "\U0001F680-\U0001F6FF"
            "\U0001F1E0-\U0001F1FF"
            "]+",
            flags=re.UNICODE,
        )
        markdown_resume = emoji_pattern.sub("", markdown_resume)
        
        # Ensure plain text list bullets
        markdown_resume = markdown_resume.replace('•', '-')
        markdown_resume = markdown_resume.replace('◦', '-')
        
        # Remove markdown emphasis for pure ATS parsing
        markdown_resume = markdown_resume.replace("**", "")
        markdown_resume = markdown_resume.replace("__", "")
        
        # Fix spacing issues safely (e.g. IBMCognos -> IBM Cognos)
        markdown_resume = re.sub(r'(?<=[a-zA-Z])(?=[A-Z][a-z])', ' ', markdown_resume)
        markdown_resume = re.sub(r'(\w)\(', r'\1 (', markdown_resume)
        
        # Remove markdown tables
        lines = markdown_resume.split('\n')
        cleaned_lines = []
        for line in lines:
            if '|' in line:
                line = line.replace('|', ' ')
            cleaned_lines.append(line)
            
        markdown_resume = '\n'.join(cleaned_lines)

        # Remove excessive blank lines
        markdown_resume = re.sub(r'\n{3,}', '\n\n', markdown_resume)
                
        return markdown_resume.strip()
import re

class ATSOptimizer:
    def optimize(self, markdown_resume: str) -> str:
        """
        Enforces ATS formatting rules:
        - strip markdown code fences
        - fix whitespace issues
        - clean up unsupported formatting
        - plain text bullets where necessary
        - remove icons or emojis
        """
        
        # Strip markdown code block wrappers (```markdown ... ```)
        markdown_resume = re.sub(r'^```(?:markdown)?\s*\n?', '', markdown_resume)
        markdown_resume = re.sub(r'\n?```\s*$', '', markdown_resume)
        
        # Remove emojis
        markdown_resume = re.compile(r'[\U00010000-\U0010ffff]', flags=re.UNICODE).sub(r'', markdown_resume)
        
        # Ensure plain text list bullets
        markdown_resume = markdown_resume.replace('•', '-')
        markdown_resume = markdown_resume.replace('◦', '-')
        
        # Fix common whitespace collapsing issues
        # Add space between lowercase/digit followed by uppercase (e.g. "IBMCognos" -> "IBM Cognos")
        markdown_resume = re.sub(r'([a-z])([A-Z])', r'\1 \2', markdown_resume)
        # Add space between a word and opening paren (e.g. "Python(Pandas" -> "Python (Pandas")
        markdown_resume = re.sub(r'(\w)\(', r'\1 (', markdown_resume)
        
        # Remove markdown tables
        lines = markdown_resume.split('\n')
        cleaned_lines = []
        for line in lines:
            if re.match(r'^\s*\|?(:?-+:?\|)+(:?-+:?)\|?\s*$', line):
                continue
            if line.strip().startswith('|') and line.strip().endswith('|'):
                cleaned_lines.append(line.replace('|', ' ').strip())
            else:
                cleaned_lines.append(line)
                
        return '\n'.join(cleaned_lines)

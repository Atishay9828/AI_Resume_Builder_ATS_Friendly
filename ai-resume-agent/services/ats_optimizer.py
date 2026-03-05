class ATSOptimizer:
    def optimize(self, markdown_resume: str) -> str:
        """
        Enforces ATS formatting rules:
        - clean up unsupported formatting
        - plain text bullets where necessary
        - single column (handled by the template primarily, but we can clean text here)
        - remove icons or emojis
        """
        import re
        
        # Remove emojis
        markdown_resume = re.compile(r'[\U00010000-\U0010ffff]', flags=re.UNICODE).sub(r'', markdown_resume)
        
        # Ensure plain text list bullets (replace complex ones with simple dashes or asterisks)
        markdown_resume = markdown_resume.replace('•', '-')
        markdown_resume = markdown_resume.replace('◦', '-')
        
        # Remove markdown tables
        # Simple heuristic: remove lines that look like table dividers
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

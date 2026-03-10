import re


class ATSOptimizer:
    def optimize(self, markdown_resume: str) -> str:

        # Remove code fences
        markdown_resume = re.sub(r'^```(?:markdown)?\s*\n?', '', markdown_resume)
        markdown_resume = re.sub(r'\n?```\s*$', '', markdown_resume)

        # Ensure plain text list bullets
        markdown_resume = markdown_resume.replace('•', '-')
        markdown_resume = markdown_resume.replace('◦', '-')
        
        # Remove markdown emphasis for pure ATS parsing
        markdown_resume = markdown_resume.replace("**", "")
        markdown_resume = markdown_resume.replace("__", "")

        # Extract and preserve markdown links and URLs to avoid breaking them
        links = []
        def link_replacer(match):
            links.append(match.group(0))
            return f"__LINK_PLACEHOLDER_{len(links)-1}__"
        markdown_resume = re.sub(r'\[([^\]]+)\]\([^\)]+\)', link_replacer, markdown_resume)
        
        urls = []
        def url_replacer(match):
            urls.append(match.group(0))
            return f"__URL_PLACEHOLDER_{len(urls)-1}__"
        markdown_resume = re.sub(r'https?://[^\s<>]+', url_replacer, markdown_resume)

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
        
        # Fix spacing issues safely (e.g. IBMCognos -> IBM Cognos)
        markdown_resume = re.sub(r'(?<=[a-zA-Z])(?=[A-Z][a-z])', ' ', markdown_resume)
        markdown_resume = re.sub(r'(\w)\(', r'\1 (', markdown_resume)
        
        # Restore URLs and Links
        for i, url in enumerate(urls):
            markdown_resume = markdown_resume.replace(f"__URL_PLACEHOLDER_{i}__", url)
        for i, link in enumerate(links):
            markdown_resume = markdown_resume.replace(f"__LINK_PLACEHOLDER_{i}__", link)

        # Remove excessive blank lines
        markdown_resume = re.sub(r'\n{3,}', '\n\n', markdown_resume)
                
        return markdown_resume.strip()
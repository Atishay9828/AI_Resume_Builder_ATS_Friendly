import os
import markdown
import pdfkit
from jinja2 import Environment, FileSystemLoader
from utils.logger import logger
from config.settings import settings


class PDFExporter:

    def __init__(self):
        """
        Configure wkhtmltopdf path.
        """
        # Auto-detect common install locations
        wkhtmltopdf_path = os.getenv("WKHTMLTOPDF_PATH")
        default_path = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"

        if wkhtmltopdf_path and os.path.exists(wkhtmltopdf_path):
            self.config = pdfkit.configuration(wkhtmltopdf=wkhtmltopdf_path)
        elif os.path.exists(default_path):
            self.config = pdfkit.configuration(wkhtmltopdf=default_path)
        else:
            self.config = None
        # Setup Jinja environment
        self.template_dir = os.path.join(settings.DATA_DIR, "resume_templates")
        self.env = Environment(loader=FileSystemLoader(self.template_dir))
        
    def export(self, markdown_text: str, filename: str, sub_dir: str = "resumes") -> str:
        """
        Converts markdown resume to PDF using templates.
        """
        try:
            # Convert markdown to HTML, enable extra extension to parse markdown inside <div> tags
            # nl2br ensures single newlines become hard breaks (<br>)
            html_text = markdown.markdown(markdown_text, extensions=['extra', 'nl2br'])
            
            # Load the ATS HTML template
            template = self.env.get_template("ats_template.html")
            
            # Render the final HTML string
            styled_html = template.render(content=html_text)
            
            output_dir = os.path.join(settings.OUTPUT_DIR, sub_dir)
            os.makedirs(output_dir, exist_ok=True)
            output_path = os.path.join(output_dir, filename)
            
            # Set pdfkit margins directly so text is physically indented from edges
            options = {
                'page-size': 'Letter',
                'margin-top': '8mm',
                'margin-right': '8mm',
                'margin-bottom': '8mm',
                'margin-left': '11mm', # Extra padding on left side as requested
                'encoding': "UTF-8",
                'no-outline': None,
                'disable-smart-shrinking': ''
            }
            pdfkit.from_string(styled_html, output_path, options=options, configuration=self.config)
            
            logger.info(f"Successfully generated PDF: {output_path}")
            return output_path
        except Exception as e:
            logger.error(f"Error generating PDF: {str(e)}")
            # Fallback to saving as markdown natively
            output_dir = os.path.join(settings.OUTPUT_DIR, sub_dir)
            os.makedirs(output_dir, exist_ok=True)
            output_path = os.path.join(output_dir, filename.replace(".pdf", ".md"))
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(markdown_text)
            logger.info(f"Saved Markdown fallback: {output_path}")
            return output_path
import os
import markdown
import pdfkit
from utils.logger import logger

class PDFExporter:
    def export(self, markdown_text: str, filename: str) -> str:
        """
        Converts markdown resume to PDF.
        """
        try:
            # Convert markdown to HTML
            html_text = markdown.markdown(markdown_text)
            
            # Add some basic CSS for single column ATS format
            styled_html = f\"\"\"
            <html>
                <head>
                    <style>
                        body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 40px; line-height: 1.6; color: #333; }}
                        h1 {{ font-size: 24px; text-transform: uppercase; border-bottom: 2px solid #333; margin-bottom: 20px; }}
                        h2 {{ font-size: 18px; text-transform: uppercase; border-bottom: 1px solid #ccc; margin-top: 30px; margin-bottom: 15px; }}
                        h3 {{ font-size: 16px; margin-bottom: 5px; }}
                        p {{ margin: 5px 0; }}
                        ul {{ padding-left: 20px; }}
                        li {{ margin-bottom: 5px; }}
                    </style>
                </head>
                <body>
                    {html_text}
                </body>
            </html>
            \"\"\"
            
            output_dir = os.path.join("outputs", "resumes")
            os.makedirs(output_dir, exist_ok=True)
            output_path = os.path.join(output_dir, filename)
            
            # Using pdfkit requires wkhtmltopdf installed on the system, 
            # this works if vkhtmltopdf is in PATH.
            options = {
                'page-size': 'Letter',
                'margin-top': '0.75in',
                'margin-right': '0.75in',
                'margin-bottom': '0.75in',
                'margin-left': '0.75in',
                'encoding': "UTF-8",
                'no-outline': None
            }
            pdfkit.from_string(styled_html, output_path, options=options)
            
            logger.info(f"Successfully generated PDF: {output_path}")
            return output_path
        except Exception as e:
            logger.error(f"Error generating PDF: {str(e)}")
            # Fallback to saving as markdown
            output_path = os.path.join("outputs", "resumes", filename.replace(".pdf", ".md"))
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(markdown_text)
            logger.info(f"Saved as Markdown fallback: {output_path}")
            return output_path

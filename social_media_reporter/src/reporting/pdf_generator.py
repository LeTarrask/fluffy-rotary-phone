# social_media_reporter/src/reporting/pdf_generator.py
import os
from weasyprint import HTML

# Set up the output directory
REPORTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'reports'))
os.makedirs(REPORTS_DIR, exist_ok=True)

def generate_pdf_report(html_string, brand_id):
    """
    Generates a PDF report from an HTML string and saves it to a file.

    Args:
        html_string (str): The HTML content of the report.
        brand_id (str): The ID of the brand, used for naming the output file.

    Returns:
        str: The path to the generated PDF file, or None if an error occurred.
    """
    if not html_string:
        print(f"ERROR: Cannot generate PDF for {brand_id} because the HTML string is empty.")
        return None

    try:
        # We need to provide a base_url so WeasyPrint can find the CSS file.
        # The CSS file is in the templates directory.
        base_url = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'templates'))

        pdf_file_path = os.path.join(REPORTS_DIR, f"{brand_id}_report.pdf")

        print(f"Generating PDF report for {brand_id} at {pdf_file_path}...")
        HTML(string=html_string, base_url=base_url).write_pdf(pdf_file_path)

        print(f"  - Successfully generated PDF report.")
        return pdf_file_path
    except Exception as e:
        print(f"ERROR: Could not generate PDF report for {brand_id}: {e}")
        return None

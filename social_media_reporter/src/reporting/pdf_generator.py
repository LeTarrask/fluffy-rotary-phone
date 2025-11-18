# social_media_reporter/src/reporting/pdf_generator.py
import os
from weasyprint import HTML

REPORTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'reports'))
os.makedirs(REPORTS_DIR, exist_ok=True)

def generate_pdf_report(html_string, brand_id):
    """
    Generates a PDF report from an HTML string.
    """
    if not html_string:
        print(f"ERROR: Cannot generate PDF for {brand_id} because the HTML string is empty.")
        return None

    try:
        base_url = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'templates'))
        pdf_file_path = os.path.join(REPORTS_DIR, f"{brand_id}_report.pdf")

        print(f"Generating PDF report for {brand_id} at {pdf_file_path}...")
        HTML(string=html_string, base_url=base_url).write_pdf(pdf_file_path)

        print(f"  - Successfully generated PDF report.")
        return pdf_file_path
    except Exception as e:
        print(f"ERROR: Could not generate PDF report for {brand_id}: {e}")
        return None

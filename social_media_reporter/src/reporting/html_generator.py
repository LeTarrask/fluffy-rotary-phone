# social_media_reporter/src/reporting/html_generator.py
import os
from jinja2 import Environment, FileSystemLoader

TEMPLATE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'templates'))
jinja_env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))

def render_html_report(brand_config, report_data):
    """
    Renders the report data into an HTML string.
    """
    template_name = brand_config.get('template', 'brand1_template.html')
    try:
        template = jinja_env.get_template(template_name)
        context = {**brand_config, **report_data}
        print(f"Rendering HTML report for {report_data['brand_id']} using template {template_name}...")
        return template.render(context)
    except Exception as e:
        print(f"ERROR: Could not render HTML report for {report_data['brand_id']}: {e}")
        return None

# social_media_reporter/generate_report.py
import asyncio
import os
import sys

# Ensure the 'src' module can be found
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data_collection.main_collector import run_collection
from src.utils.image_handler import download_thumbnails_for_top_posts
from src.data_processing.post_ranking import get_top_posts, update_top_posts_in_db
from src.data_processing.data_aggregator import aggregate_report_data
from src.reporting.html_generator import render_html_report
from src.reporting.pdf_generator import generate_pdf_report
from src.utils.config import load_brands

def process_top_posts():
    """Identifies and marks the top-performing posts for each brand."""
    print("\nIdentifying top-performing posts...")
    brands = load_brands() or {}
    for brand_id, config in brands.items():
        for platform in config.get('accounts', {}):
            print(f"  - Ranking posts for {brand_id} on {platform}...")
            top_post_ids = get_top_posts(brand_id, platform)
            if top_post_ids:
                update_top_posts_in_db(top_post_ids)
                print(f"    - Marked {len(top_post_ids)} posts as top performers.")

def generate_reports():
    """Generates a PDF report for each configured brand."""
    print("\nGenerating reports...")
    brands = load_brands() or {}
    for brand_id, config in brands.items():
        report_data = aggregate_report_data(brand_id)
        html_string = render_html_report(config, report_data)
        generate_pdf_report(html_string, brand_id)

def main():
    """Main function to generate social media reports."""
    print("Starting social media report generation process...")
    asyncio.run(run_collection())
    process_top_posts()
    download_thumbnails_for_top_posts()
    generate_reports()
    print("\nReport generation process complete.")

if __name__ == "__main__":
    main()

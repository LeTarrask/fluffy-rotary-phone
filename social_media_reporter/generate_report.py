# social_media_reporter/generate_report.py
import asyncio
from src.data_collection.main_collector import run_collection, download_thumbnails_for_top_posts
from src.data_processing.post_ranking import get_top_posts, update_top_posts_in_db
from src.data_processing.data_aggregator import aggregate_report_data
from src.reporting.html_generator import render_html_report
from src.reporting.pdf_generator import generate_pdf_report
from src.utils.config import load_brands

def process_top_posts():
    """
    Identifies and marks the top-performing posts for each brand.
    """
    print("\nIdentifying top-performing posts...")
    brands = load_brands() or {}

    for brand_id, config in brands.items():
        for platform in config.get('accounts', {}):
            print(f"  - Ranking posts for {brand_id} on {platform}...")
            top_posts = get_top_posts(brand_id, platform)
            if top_posts:
                update_top_posts_in_db(top_posts)
                print(f"    - Marked {len(top_posts)} posts as top performers.")

def generate_reports():
    """
    Generates a PDF report for each configured brand.
    """
    print("\nGenerating reports...")
    brands = load_brands() or {}

    for brand_id, config in brands.items():
        # 1. Aggregate all data from the database
        report_data = aggregate_report_data(brand_id)

        # 2. Render the HTML template
        html_string = render_html_report(config, report_data)

        # 3. Generate the PDF
        generate_pdf_report(html_string, brand_id)

def main():
    """
    Main function to generate social media reports.
    """
    print("Starting social media report generation process...")

    # Step 1: Collect and store data
    asyncio.run(run_collection())

    # Step 2: Identify and mark top-performing posts
    process_top_posts()

    # Step 3: Download thumbnails for top posts
    download_thumbnails_for_top_posts()

    # Step 4: Generate a PDF report for each brand
    generate_reports()

    print("\nReport generation process complete.")

if __name__ == "__main__":
    import sys
    import os
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

    main()

# social_media_reporter/generate_report.py
import asyncio
from src.data_collection.main_collector import run_collection, download_thumbnails_for_top_posts
from src.data_processing.post_ranking import get_top_posts, update_top_posts_in_db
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

    # TODO:
    # 4. Generate PDF report from the processed data

    print("\nReport generation process complete.")

if __name__ == "__main__":
    import sys
    import os
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

    main()

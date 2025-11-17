# social_media_reporter/src/core/database.py
import sqlite3
import os
import json
from contextlib import contextmanager

# Construct the path to the database file
DB_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data'))
DB_PATH = os.path.join(DB_DIR, 'reports.db')

@contextmanager
def get_db_connection():
    """Context manager for a SQLite database connection."""
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
    finally:
        conn.close()

def insert_metric(brand_id, platform, metric_date, metric_name, metric_value, data_source, related_id=None):
    """Inserts a single metric record into the metrics table."""
    sql = """
    INSERT INTO metrics (brand_id, platform, metric_date, metric_name, metric_value, data_source, related_id)
    VALUES (?, ?, ?, ?, ?, ?, ?);
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (brand_id, platform, metric_date, metric_name, metric_value, data_source, related_id))
            conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return False

def insert_post(post_data):
    """
    Inserts a post record into the posts table.
    post_data is a dictionary with keys matching the table columns.
    """
    # Truncate caption to 1000 characters
    if 'caption' in post_data and post_data['caption']:
        post_data['caption'] = post_data['caption'][:1000]

    sql = """
    INSERT OR REPLACE INTO posts (
        post_id, brand_id, platform, post_date, caption, hashtags,
        post_url, thumbnail_path, is_top_performer, likes, comments, engagement_rate, reach
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
    """
    values = (
        post_data.get('post_id'),
        post_data.get('brand_id'),
        post_data.get('platform'),
        post_data.get('post_date'),
        post_data.get('caption'),
        post_data.get('hashtags'),
        post_data.get('post_url'),
        post_data.get('thumbnail_path'),
        post_data.get('is_top_performer', 0),
        post_data.get('likes'),
        post_data.get('comments'),
        post_data.get('engagement_rate'),
        post_data.get('reach')
    )
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, values)
            conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return False

def insert_raw_response(platform, brand_id, endpoint, response_data, status_code):
    """Inserts a raw API response into the raw_responses table."""
    sql = """
    INSERT INTO raw_responses (platform, brand_id, endpoint, response_data, status_code)
    VALUES (?, ?, ?, ?, ?);
    """
    # Ensure response_data is a JSON string
    if not isinstance(response_data, str):
        response_data = json.dumps(response_data)

    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (platform, brand_id, endpoint, response_data, status_code))
            conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return False

if __name__ == '__main__':
    # For testing purposes - requires db_setup.py to have been run
    print(f"Using database at: {DB_PATH}")

    # Test metric insertion
    insert_metric('brand1', 'instagram', '2023-10-26', 'followers', 1000, 'direct_api')
    insert_metric('brand1', 'instagram', '2023-10-26', 'likes', 100, 'direct_api', related_id='12345_ig')

    # Test post insertion
    post = {
        'post_id': '12345_ig',
        'brand_id': 'brand1',
        'platform': 'instagram',
        'post_date': '2023-10-26T10:00:00',
        'caption': 'This is a test caption.',
        'hashtags': '#test,#python',
        'post_url': 'https://instagram.com/p/12345',
        'thumbnail_path': '/data/thumbnails/12345.jpg',
        'is_top_performer': 1,
        'engagement_rate': 0.05,
        'reach': 5000
    }
    insert_post(post)

    # Test raw response insertion
    response = {'data': {'followers': 1000}}
    insert_raw_response('instagram', 'brand1', '/metrics', response, 200)

    print("Test data inserted successfully.")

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
        post_id, brand_id, platform, post_date, caption, hashtags, post_url,
        thumbnail_path, is_top_performer, likes, comments
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
    """
    values = (
        post_data.get('post_id'),
        post_data.get('brand_id'),
        post_data.get('platform'),
        post_data.get('post_date'),
        post_data.get('caption'),
        ",".join(post_data.get('hashtags', [])), # Store as comma-separated string
        post_data.get('post_url'),
        post_data.get('thumbnail_path'),
        post_data.get('is_top_performer', 0),
        post_data.get('likes'),
        post_data.get('comments')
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

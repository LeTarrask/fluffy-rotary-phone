# social_media_reporter/src/core/db_setup.py
import sqlite3
import os

# Construct the path to the database file relative to this script
DB_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data'))
DB_PATH = os.path.join(DB_DIR, 'reports.db')

def create_tables():
    """Creates the necessary tables in the SQLite database."""
    # Ensure the data directory exists
    os.makedirs(DB_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Core metrics table (all brands, all platforms)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS metrics (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        brand_id TEXT NOT NULL,          -- e.g., "brand1", "competitor_x"
        platform TEXT NOT NULL,          -- "instagram", "facebook", "youtube", "tiktok"
        metric_date DATE NOT NULL,       -- Date of the metric
        metric_name TEXT NOT NULL,       -- "followers", "engagement_rate", "reach", etc.
        metric_value REAL NOT NULL,
        related_id TEXT,                 -- e.g., post ID for likes/comments
        data_source TEXT NOT NULL,       -- "metricool" or "direct"
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    # Posts metadata table (for top-performing content)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        post_id TEXT PRIMARY KEY,        -- Platform-specific post ID
        brand_id TEXT NOT NULL,
        platform TEXT NOT NULL,
        post_date DATETIME NOT NULL,
        caption TEXT,                   -- Post text (truncate to 1000 chars)
        hashtags TEXT,                  -- Comma-separated hashtags
        post_url TEXT NOT NULL,         -- Original post URL
        thumbnail_path TEXT,            -- Path to local thumbnail file
        is_top_performer BOOLEAN DEFAULT 0,
        likes INTEGER,
        comments INTEGER,
        engagement_rate REAL,
        reach INTEGER
    );
    """)

    # Raw API responses for debugging
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS raw_responses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        platform TEXT NOT NULL,
        brand_id TEXT NOT NULL,
        endpoint TEXT NOT NULL,
        response_data TEXT NOT NULL,    -- JSON string
        status_code INTEGER NOT NULL
    );
    """)

    conn.commit()
    conn.close()
    print(f"Database tables created successfully at {DB_PATH}")

if __name__ == '__main__':
    create_tables()

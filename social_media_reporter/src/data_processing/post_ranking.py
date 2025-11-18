# social_media_reporter/src/data_processing/post_ranking.py
from ..core.database import get_db_connection

def calculate_engagement_rate(likes, comments, followers):
    """Calculates a simple engagement rate."""
    if followers == 0:
        return 0
    return ((likes + comments) / followers) * 100

def get_top_posts(brand_id, platform, limit=20):
    """
    Retrieves the top-performing posts for a given brand and platform,
    based on a simple engagement score (likes + comments).
    """
    sql = """
    SELECT post_id, likes, comments
    FROM posts
    WHERE brand_id = ? AND platform = ?
    ORDER BY (likes + comments) DESC
    LIMIT ?;
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (brand_id, platform, limit))
            return cursor.fetchall()
    except Exception as e:
        print(f"ERROR: Could not retrieve top posts for {brand_id} on {platform}: {e}")
        return []

def update_top_posts_in_db(posts):
    """
    Marks a list of post IDs as top performers in the database.
    """
    sql = "UPDATE posts SET is_top_performer = 1 WHERE post_id = ?;"
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            # posts is a list of tuples, where the first element is the post_id
            post_ids = [(post[0],) for post in posts]
            cursor.executemany(sql, post_ids)
            conn.commit()
    except Exception as e:
        print(f"ERROR: Could not update top posts in the database: {e}")

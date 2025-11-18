# social_media_reporter/src/data_processing/post_ranking.py
from ..core.database import get_db_connection

def get_top_posts(brand_id, platform, limit=20):
    """
    Retrieves the top-performing posts based on likes and comments.
    """
    sql = """
    SELECT post_id FROM posts
    WHERE brand_id = ? AND platform = ?
    ORDER BY (likes + comments) DESC
    LIMIT ?;
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (brand_id, platform, limit))
            return [row[0] for row in cursor.fetchall()]
    except Exception as e:
        print(f"ERROR: Could not retrieve top posts for {brand_id} on {platform}: {e}")
        return []

def update_top_posts_in_db(post_ids):
    """
    Marks a list of post IDs as top performers.
    """
    if not post_ids:
        return
    sql = f"UPDATE posts SET is_top_performer = 1 WHERE post_id IN ({','.join(['?']*len(post_ids))});"
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, post_ids)
            conn.commit()
    except Exception as e:
        print(f"ERROR: Could not update top posts in the database: {e}")

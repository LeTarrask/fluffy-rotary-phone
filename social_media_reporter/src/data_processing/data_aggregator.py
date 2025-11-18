# social_media_reporter/src/data_processing/data_aggregator.py
import datetime
from ..core.database import get_db_connection

def get_latest_follower_counts(brand_id):
    """
    Retrieves the most recent follower count for each platform for a given brand.
    """
    sql = """
    SELECT platform, metric_value
    FROM metrics
    WHERE brand_id = ? AND metric_name = 'followers'
    GROUP BY platform
    HAVING metric_date = MAX(metric_date);
    """
    follower_counts = {}
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (brand_id,))
            for row in cursor.fetchall():
                follower_counts[row[0]] = int(row[1])
        return follower_counts
    except Exception as e:
        print(f"ERROR: Could not get follower counts for {brand_id}: {e}")
        return {}

def get_top_performing_posts(brand_id, limit=20):
    """
    Retrieves the posts marked as top performers for a given brand.
    """
    sql = """
    SELECT post_id, platform, post_date, caption, post_url, thumbnail_path, likes, comments
    FROM posts
    WHERE brand_id = ? AND is_top_performer = 1
    ORDER BY (likes + comments) DESC
    LIMIT ?;
    """
    posts = []
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (brand_id, limit))
            # Convert rows to dictionaries for easier template rendering
            for row in cursor.fetchall():
                posts.append(dict(zip([c[0] for c in cursor.description], row)))
        return posts
    except Exception as e:
        print(f"ERROR: Could not retrieve top posts for {brand_id}: {e}")
        return []

def aggregate_report_data(brand_id):
    """
    Aggregates all necessary data for generating a report for a specific brand.
    """
    print(f"\nAggregating data for report: {brand_id}")
    report_data = {
        "brand_id": brand_id,
        "report_date": datetime.date.today().strftime("%B %d, %Y"),
        "follower_counts": get_latest_follower_counts(brand_id),
        "top_posts": get_top_performing_posts(brand_id)
        # TODO: Add more aggregate metrics like total engagement, reach, etc.
    }
    print(f"  - Follower counts: {report_data['follower_counts']}")
    print(f"  - Found {len(report_data['top_posts'])} top posts.")
    return report_data

# social_media_reporter/src/data_processing/data_aggregator.py
import datetime
from ..core.database import get_db_connection

def get_latest_follower_counts(brand_id):
    """
    Retrieves the most recent follower count for each platform.
    """
    sql = """
    SELECT platform, metric_value FROM metrics
    WHERE brand_id = ? AND metric_name = 'followers'
    AND metric_date = (SELECT MAX(metric_date) FROM metrics WHERE brand_id = ? AND metric_name = 'followers');
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (brand_id, brand_id))
            return {row[0]: int(row[1]) for row in cursor.fetchall()}
    except Exception as e:
        print(f"ERROR: Could not get follower counts for {brand_id}: {e}")
        return {}

def get_top_performing_posts(brand_id):
    """
    Retrieves posts marked as top performers.
    """
    sql = "SELECT * FROM posts WHERE brand_id = ? AND is_top_performer = 1 ORDER BY (likes + comments) DESC;"
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (brand_id,))
            return [dict(zip([c[0] for c in cursor.description], row)) for row in cursor.fetchall()]
    except Exception as e:
        print(f"ERROR: Could not retrieve top posts for {brand_id}: {e}")
        return []

def aggregate_report_data(brand_id):
    """
    Aggregates all data for generating a report.
    """
    print(f"\nAggregating data for report: {brand_id}")
    data = {
        "brand_id": brand_id,
        "report_date": datetime.date.today().strftime("%B %d, %Y"),
        "follower_counts": get_latest_follower_counts(brand_id),
        "top_posts": get_top_performing_posts(brand_id)
    }
    print(f"  - Follower counts: {data['follower_counts']}")
    print(f"  - Found {len(data['top_posts'])} top posts.")
    return data

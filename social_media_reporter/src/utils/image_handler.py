# social_media_reporter/src/utils/image_handler.py
import os
import requests
from PIL import Image
from io import BytesIO

THUMBNAIL_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'thumbnails'))
os.makedirs(THUMBNAIL_DIR, exist_ok=True)

def download_and_resize_thumbnail(post_id, image_url, size=(200, 200)):
    """
    Downloads an image, resizes it, and saves it as a JPEG thumbnail.
    """
    if not image_url:
        return None
    try:
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()

        img = Image.open(BytesIO(response.content))
        img.thumbnail(size)

        # Convert to RGB if it's not, to ensure it can be saved as JPEG
        if img.mode != 'RGB':
            img = img.convert('RGB')

        thumbnail_path = os.path.join(THUMBNAIL_DIR, f"{post_id}.jpg")
        img.save(thumbnail_path, "JPEG", quality=85)

        return thumbnail_path
    except requests.exceptions.RequestException as e:
        print(f"ERROR: Could not download image for post {post_id} from {image_url}: {e}")
        return None
    except IOError as e:
        print(f"ERROR: Could not process or save image for post {post_id}: {e}")
        return None

def download_thumbnails_for_top_posts():
    """Downloads and updates thumbnails for posts marked as top performers."""
    from ..core.database import get_db_connection
    print("\nDownloading thumbnails for top posts...")
    sql = "SELECT post_id, thumbnail_path FROM posts WHERE is_top_performer = 1 AND thumbnail_path IS NOT NULL;"
    update_sql = "UPDATE posts SET thumbnail_path = ? WHERE post_id = ?;"

    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql)
        posts_to_download = cursor.fetchall()

        for post_id, url in posts_to_download:
            local_path = download_and_resize_thumbnail(post_id, url)
            if local_path:
                cursor.execute(update_sql, (local_path, post_id))
                conn.commit()
                print(f"  - Downloaded thumbnail for post {post_id}")

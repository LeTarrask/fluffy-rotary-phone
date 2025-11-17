# social_media_reporter/src/utils/image_handler.py
import requests
import os
import hashlib
from PIL import Image
from io import BytesIO

# Define thumbnail settings
THUMBNAIL_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'thumbnails'))
THUMBNAIL_SIZE = (200, 200)
MAX_FILE_SIZE_KB = 50

def _get_image_hash(image_content):
    """Calculates the MD5 hash of the image content."""
    return hashlib.md5(image_content).hexdigest()

def process_and_save_thumbnail(image_url, post_id):
    """
    Downloads an image, resizes it to a thumbnail, and saves it
    if it meets size requirements. The filename is based on a hash
    to avoid duplicates.
    """
    try:
        # Download the image
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()
        image_content = response.content

        # Open the image with Pillow
        with Image.open(BytesIO(image_content)) as img:
            # Convert to RGB to ensure it can be saved as JPEG
            img = img.convert('RGB')

            # Resize the image
            img.thumbnail(THUMBNAIL_SIZE)

            # Save the thumbnail to a buffer to check its size
            buffer = BytesIO()
            img.save(buffer, 'JPEG', quality=85, optimize=True)

            # Check if the file size is within limits
            if buffer.tell() / 1024 > MAX_FILE_SIZE_KB:
                # If too large, try reducing quality
                buffer = BytesIO()
                img.save(buffer, 'JPEG', quality=70, optimize=True)

            # If still too large, skip saving
            if buffer.tell() / 1024 > MAX_FILE_SIZE_KB:
                print(f"Warning: Thumbnail for {post_id} is too large after compression. Skipping.")
                return None

            # Generate filename based on content hash
            image_hash = _get_image_hash(buffer.getvalue())
            filename = f"{image_hash}.jpg"
            filepath = os.path.join(THUMBNAIL_DIR, filename)

            # Ensure the thumbnails directory exists
            os.makedirs(THUMBNAIL_DIR, exist_ok=True)

            # Save the file if it doesn't already exist
            if not os.path.exists(filepath):
                with open(filepath, 'wb') as f:
                    f.write(buffer.getvalue())

            return filepath

    except requests.exceptions.RequestException as e:
        print(f"Error downloading image for post {post_id}: {e}")
        return None
    except IOError as e:
        print(f"Error processing image for post {post_id}: {e}")
        return None

if __name__ == '__main__':
    # For testing purposes
    # A placeholder image URL
    test_image_url = "https://via.placeholder.com/300"
    test_post_id = "test_post_123"

    print(f"Attempting to download and process thumbnail from {test_image_url}")
    saved_path = process_and_save_thumbnail(test_image_url, test_post_id)

    if saved_path:
        print(f"Thumbnail saved successfully at: {saved_path}")
        # Verify it exists
        if os.path.exists(saved_path):
            print("File exists on disk.")
    else:
        print("Failed to save thumbnail.")

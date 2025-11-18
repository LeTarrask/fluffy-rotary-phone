# social_media_reporter/src/data_collection/tiktok_api.py
from tiktokapipy.async_api import AsyncTikTokAPI

class TikTokAPI:
    """
    An asynchronous client for interacting with the unofficial TikTok API.
    """

    def __init__(self):
        """
        Initializes the TikTok API client.
        """
        self._api = None

    async def __aenter__(self):
        """
        Asynchronously initializes the API and the browser context.
        """
        self._api = await AsyncTikTokAPI().__aenter__()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """
        Asynchronously closes the browser context.
        """
        if self._api:
            await self._api.__aexit__(exc_type, exc_val, exc_tb)

    async def get_user(self, username, video_limit=30):
        """
        Retrieves a user's profile and recent videos.
        """
        if not self._api:
            raise RuntimeError("API not initialized. Use 'async with TikTokAPI() as api:'.")

        print(f"Fetching TikTok data for user @{username}...")
        try:
            user = await self._api.user(username, video_limit=video_limit)
            return user
        except Exception as e:
            print(f"ERROR: Could not fetch TikTok data for @{username}: {e}")
            return None

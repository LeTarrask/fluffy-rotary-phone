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

    async def get_user(self, username):
        """
        Retrieves a user's profile and recent videos.

        Args:
            username (str): The username of the TikTok user.

        Returns:
            User: A TikTok user object, including their videos.
        """
        if not self._api:
            raise RuntimeError("API not initialized. Use 'async with TikTokAPI() as api:'.")

        print(f"Fetching TikTok data for user @{username}...")
        try:
            user = await self._api.user(username, video_limit=30)
            return user
        except Exception as e:
            print(f"ERROR: Could not fetch TikTok data for @{username}: {e}")
            return None

async def main():
    """Main function for testing the TikTokAPI client."""
    # This is an example of how to use the async client.
    # Replace 'tiktok' with a real username for testing.
    username_to_test = "tiktok"

    print(f"Attempting to fetch data for @{username_to_test}...")
    async with TikTokAPI() as api:
        user_data = await api.get_user(username_to_test)
        if user_data:
            print(f"Successfully fetched data for @{user_data.user.unique_id}")
            print(f"Followers: {user_data.user.stats.follower_count}")
            print(f"Videos found: {len(user_data.videos)}")
            if user_data.videos:
                print(f"  - Latest video title: '{user_data.videos[0].desc}'")
                print(f"    Likes: {user_data.videos[0].stats.digg_count}")
        else:
            print(f"Failed to fetch data for @{username_to_test}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

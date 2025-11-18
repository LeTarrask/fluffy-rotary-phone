import unittest
from unittest.mock import patch, AsyncMock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from social_media_reporter.src.data_collection.tiktok_api import TikTokAPI

class TestTikTokAPI(unittest.IsolatedAsyncioTestCase):
    @patch('social_media_reporter.src.data_collection.tiktok_api.AsyncTikTokAPI')
    async def test_get_user(self, MockAsyncTikTokAPI):
        mock_api_instance = MockAsyncTikTokAPI.return_value
        mock_api_instance.__aenter__.return_value = mock_api_instance
        mock_user_data = AsyncMock()
        mock_api_instance.user = AsyncMock(return_value=mock_user_data)

        async with TikTokAPI() as api:
            user_data = await api.get_user("testuser")

        self.assertIsNotNone(user_data)
        mock_api_instance.user.assert_called_once_with("testuser", video_limit=30)

if __name__ == "__main__":
    unittest.main()

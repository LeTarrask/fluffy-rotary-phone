# tests/test_tiktok_api.py

import unittest
from unittest.mock import patch, AsyncMock

# Adjust sys.path to ensure the src module is found
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from social_media_reporter.src.data_collection.tiktok_api import TikTokAPI

class TestTikTokAPI(unittest.IsolatedAsyncioTestCase):
    """
    Tests for the TikTokAPI client.
    """

    @patch('social_media_reporter.src.data_collection.tiktok_api.AsyncTikTokAPI')
    async def test_get_user_success(self, MockAsyncTikTokAPI):
        """
        Test retrieving a user's data successfully.
        """
        # Mock the async context manager and the user method
        mock_api_instance = MockAsyncTikTokAPI.return_value
        mock_api_instance.__aenter__.return_value = mock_api_instance

        # Create a mock user object with the necessary attributes
        mock_user_data = AsyncMock()
        mock_user_data.user.unique_id = "testuser"
        mock_user_data.user.stats.follower_count = 100
        mock_user_data.videos = [AsyncMock()] # Mock a list with one video

        # Make the user method an AsyncMock that returns our mock data
        mock_api_instance.user = AsyncMock(return_value=mock_user_data)

        async with TikTokAPI() as api:
            user_data = await api.get_user("testuser")

        self.assertIsNotNone(user_data)
        self.assertEqual(user_data.user.unique_id, "testuser")
        self.assertEqual(user_data.user.stats.follower_count, 100)
        self.assertEqual(len(user_data.videos), 1)

        # Verify that the user method was called
        mock_api_instance.user.assert_called_once_with("testuser", video_limit=30)

    @patch('social_media_reporter.src.data_collection.tiktok_api.AsyncTikTokAPI')
    async def test_get_user_failure(self, MockAsyncTikTokAPI):
        """
        Test the client's behavior when the API call fails.
        """
        # Mock the user method to raise an exception
        mock_api_instance = MockAsyncTikTokAPI.return_value
        mock_api_instance.__aenter__.return_value = mock_api_instance
        mock_api_instance.user.side_effect = Exception("API Error")

        async with TikTokAPI() as api:
            user_data = await api.get_user("nonexistentuser")

        self.assertIsNone(user_data)

if __name__ == "__main__":
    unittest.main()

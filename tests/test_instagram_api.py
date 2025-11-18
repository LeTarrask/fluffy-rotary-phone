import unittest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from social_media_reporter.src.data_collection.instagram_api import InstagramAPI

class TestInstagramAPI(unittest.TestCase):
    def setUp(self):
        self.client = InstagramAPI("test_id", "test_secret", "test_token")

    @patch('social_media_reporter.src.data_collection.instagram_api.requests.get')
    def test_get_user_profile(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"id": "123", "username": "testuser"}
        mock_get.return_value = mock_response

        profile = self.client.get_user_profile()
        self.assertEqual(profile["username"], "testuser")
        mock_get.assert_called_once_with(f"{self.client.base_url}/me", params={"fields": "id,username", "access_token": "test_token"})

    @patch('social_media_reporter.src.data_collection.instagram_api.requests.get')
    def test_get_user_media(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"data": [{"id": "456"}]}
        mock_get.return_value = mock_response

        media = self.client.get_user_media()
        self.assertEqual(len(media), 1)
        mock_get.assert_called_once_with(f"{self.client.base_url}/me/media", params={"fields": "id,caption,media_type,media_url,thumbnail_url,timestamp,like_count,comments_count", "access_token": "test_token"})

if __name__ == "__main__":
    unittest.main()

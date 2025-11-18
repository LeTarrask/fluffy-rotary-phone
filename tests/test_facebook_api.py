import unittest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from social_media_reporter.src.data_collection.facebook_api import FacebookAPI

class TestFacebookAPI(unittest.TestCase):
    def setUp(self):
        self.client = FacebookAPI("test_token")

    @patch('social_media_reporter.src.data_collection.facebook_api.requests.get')
    def test_get_page_info(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"id": "123", "name": "Test Page"}
        mock_get.return_value = mock_response

        info = self.client.get_page_info("123")
        self.assertEqual(info["name"], "Test Page")
        mock_get.assert_called_once_with(f"{self.client.base_url}/123", params={"fields": "id,name,fan_count", "access_token": "test_token"})

    @patch('social_media_reporter.src.data_collection.facebook_api.requests.get')
    def test_get_page_posts(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"data": [{"id": "456"}]}
        mock_get.return_value = mock_response

        posts = self.client.get_page_posts("123")
        self.assertEqual(len(posts), 1)
        mock_get.assert_called_once_with(f"{self.client.base_url}/123/posts", params={"fields": "id,message,created_time,permalink_url,full_picture,likes.summary(true),comments.summary(true)", "limit": 100, "access_token": "test_token"})

if __name__ == "__main__":
    unittest.main()

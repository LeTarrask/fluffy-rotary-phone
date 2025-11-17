# tests/test_facebook_api.py

import unittest
from unittest.mock import patch, MagicMock
import requests

# Adjust sys.path to ensure the src module is found
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from social_media_reporter.src.data_collection.facebook_api import FacebookAPI

class TestFacebookAPI(unittest.TestCase):
    """
    Tests for the FacebookAPI client.
    """

    def setUp(self):
        """
        Set up the test case.
        """
        self.access_token = "test_page_access_token"
        self.client = FacebookAPI(access_token=self.access_token)
        self.page_id = "test_page_id"

    @patch('social_media_reporter.src.data_collection.facebook_api.requests.get')
    def test_get_page_info_success(self, mock_get):
        """
        Test retrieving a Page's info successfully.
        """
        # Configure the mock for a successful response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"id": self.page_id, "name": "Test Page", "fan_count": 12345}
        mock_get.return_value = mock_response

        info = self.client.get_page_info(self.page_id)
        self.assertEqual(info["name"], "Test Page")
        self.assertEqual(info["fan_count"], 12345)

        # Verify the API call
        expected_url = f"{self.client.base_url}/{self.page_id}"
        expected_params = {"fields": "id,name,fan_count", "access_token": self.access_token}
        mock_get.assert_called_once_with(expected_url, params=expected_params)

    @patch('social_media_reporter.src.data_collection.facebook_api.requests.get')
    def test_get_page_posts_success(self, mock_get):
        """
        Test retrieving a Page's posts successfully.
        """
        # Mock a successful response with post data
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "data": [{"id": f"{self.page_id}_1", "message": "First post"}]
        }
        mock_get.return_value = mock_response

        posts = self.client.get_page_posts(self.page_id, limit=1)
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0]["message"], "First post")

        # Verify the API call
        expected_url = f"{self.client.base_url}/{self.page_id}/posts"
        expected_params = {
            "fields": "id,message,created_time,permalink_url",
            "access_token": self.access_token,
            "limit": 1
        }
        mock_get.assert_called_once_with(expected_url, params=expected_params)

    @patch('social_media_reporter.src.data_collection.facebook_api.requests.get')
    def test_api_call_failure(self, mock_get):
        """
        Test how the client handles a failed API call (e.g., 404 Not Found).
        """
        # Mock a failed response
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError("Not Found")
        mock_get.return_value = mock_response

        with self.assertRaises(requests.exceptions.HTTPError):
            self.client.get_page_info("non_existent_page")

if __name__ == "__main__":
    unittest.main()

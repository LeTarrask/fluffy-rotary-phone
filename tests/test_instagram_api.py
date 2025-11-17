# tests/test_instagram_api.py

import unittest
from unittest.mock import patch, MagicMock
import requests

# It's good practice to adjust the sys.path to ensure modules are found
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from social_media_reporter.src.data_collection.instagram_api import InstagramAPI

class TestInstagramAPI(unittest.TestCase):
    """
    Tests for the InstagramAPI client.
    """

    def setUp(self):
        """
        Set up the test case.
        """
        self.client = InstagramAPI(client_id="test_id", client_secret="test_secret")
        self.access_token = "test_token"

    @patch('social_media_reporter.src.data_collection.instagram_api.requests.get')
    def test_get_user_profile_success(self, mock_get):
        """
        Test retrieving a user's profile successfully.
        """
        # Configure the mock to return a successful response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"id": "123", "username": "testuser"}
        mock_get.return_value = mock_response

        profile = self.client.get_user_profile(access_token=self.access_token)
        self.assertEqual(profile["username"], "testuser")

        # Verify that requests.get was called correctly
        expected_url = f"{self.client.base_url}/me"
        expected_params = {"fields": "id,username", "access_token": self.access_token}
        mock_get.assert_called_once_with(expected_url, params=expected_params)

    @patch('social_media_reporter.src.data_collection.instagram_api.requests.get')
    def test_get_user_media_success(self, mock_get):
        """
        Test retrieving a user's media successfully.
        """
        # Configure the mock for a successful response with media data
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "data": [
                {"id": "456", "caption": "Test caption"}
            ]
        }
        mock_get.return_value = mock_response

        media = self.client.get_user_media(access_token=self.access_token)
        self.assertEqual(len(media), 1)
        self.assertEqual(media[0]["caption"], "Test caption")

        # Verify the API call
        expected_url = f"{self.client.base_url}/me/media"
        expected_params = {"fields": "id,caption,media_type,media_url,timestamp", "access_token": self.access_token}
        mock_get.assert_called_once_with(expected_url, params=expected_params)

    @patch('social_media_reporter.src.data_collection.instagram_api.requests.get')
    def test_get_user_media_empty(self, mock_get):
        """
        Test retrieving a user's media when there is none.
        """
        # Mock a response with an empty data list
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"data": []}
        mock_get.return_value = mock_response

        media = self.client.get_user_media(access_token=self.access_token)
        self.assertEqual(len(media), 0)

    @patch('social_media_reporter.src.data_collection.instagram_api.requests.get')
    def test_api_call_failure(self, mock_get):
        """
        Test how the client handles a failed API call.
        """
        # Mock a failed response
        mock_response = MagicMock()
        mock_response.status_code = 400
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError("Bad Request")
        mock_get.return_value = mock_response

        # Verify that the appropriate exception is raised
        with self.assertRaises(requests.exceptions.HTTPError):
            self.client.get_user_profile(access_token=self.access_token)

if __name__ == "__main__":
    unittest.main()

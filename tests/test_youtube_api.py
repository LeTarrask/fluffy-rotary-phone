# tests/test_youtube_api.py

import unittest
from unittest.mock import patch, MagicMock
import requests

# Adjust sys.path to ensure the src module is found
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from social_media_reporter.src.data_collection.youtube_api import YouTubeAPI

class TestYouTubeAPI(unittest.TestCase):
    """
    Tests for the YouTubeAPI client.
    """

    def setUp(self):
        """
        Set up the test case.
        """
        self.api_key = "test_api_key"
        self.client = YouTubeAPI(api_key=self.api_key)
        self.channel_id = "test_channel_id"

    @patch('social_media_reporter.src.data_collection.youtube_api.requests.get')
    def test_get_channel_stats_success(self, mock_get):
        """
        Test retrieving a channel's stats successfully.
        """
        # Mock a successful response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "items": [{"statistics": {"subscriberCount": "12345"}}]
        }
        mock_get.return_value = mock_response

        stats = self.client.get_channel_stats(self.channel_id)
        self.assertEqual(stats["items"][0]["statistics"]["subscriberCount"], "12345")

        # Verify the API call
        expected_url = f"{self.client.base_url}/channels"
        expected_params = {
            "part": "snippet,statistics",
            "id": self.channel_id,
            "key": self.api_key
        }
        mock_get.assert_called_once_with(expected_url, params=expected_params)

    @patch('social_media_reporter.src.data_collection.youtube_api.requests.get')
    def test_get_channel_videos_success(self, mock_get):
        """
        Test retrieving a channel's videos successfully.
        """
        # Mock a successful response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "items": [{"snippet": {"title": "Test Video"}}]
        }
        mock_get.return_value = mock_response

        videos = self.client.get_channel_videos(self.channel_id, max_results=1)
        self.assertEqual(len(videos), 1)
        self.assertEqual(videos[0]["snippet"]["title"], "Test Video")

        # Verify the API call
        expected_url = f"{self.client.base_url}/search"
        expected_params = {
            "part": "snippet",
            "channelId": self.channel_id,
            "maxResults": 1,
            "order": "date",
            "key": self.api_key
        }
        mock_get.assert_called_once_with(expected_url, params=expected_params)

    @patch('social_media_reporter.src.data_collection.youtube_api.requests.get')
    def test_api_call_failure(self, mock_get):
        """
        Test how the client handles a failed API call.
        """
        # Mock a failed response
        mock_response = MagicMock()
        mock_response.status_code = 403
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError("Forbidden")
        mock_get.return_value = mock_response

        with self.assertRaises(requests.exceptions.HTTPError):
            self.client.get_channel_stats("invalid_channel_id")

if __name__ == "__main__":
    unittest.main()

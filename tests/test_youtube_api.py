import unittest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from social_media_reporter.src.data_collection.youtube_api import YouTubeAPI

class TestYouTubeAPI(unittest.TestCase):
    def setUp(self):
        self.client = YouTubeAPI("test_key")

    @patch('social_media_reporter.src.data_collection.youtube_api.requests.get')
    def test_get_channel_stats(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"items": [{"id": "123"}]}
        mock_get.return_value = mock_response

        stats = self.client.get_channel_stats("123")
        self.assertEqual(len(stats["items"]), 1)
        mock_get.assert_called_once_with(f"{self.client.base_url}/channels", params={"part": "snippet,statistics", "id": "123", "key": "test_key"})

    @patch('social_media_reporter.src.data_collection.youtube_api.requests.get')
    def test_get_channel_videos(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"items": [{"id": "456"}]}
        mock_get.return_value = mock_response

        videos = self.client.get_channel_videos("123")
        self.assertEqual(len(videos), 1)
        mock_get.assert_called_once_with(f"{self.client.base_url}/search", params={"part": "snippet", "channelId": "123", "maxResults": 50, "order": "date", "key": "test_key"})

if __name__ == "__main__":
    unittest.main()

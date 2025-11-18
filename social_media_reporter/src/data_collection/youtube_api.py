# social_media_reporter/src/data_collection/youtube_api.py
import requests

class YouTubeAPI:
    """
    A client for interacting with the YouTube Data API v3.
    """
    API_VERSION = "v3"

    def __init__(self, api_key):
        """
        Initializes the YouTube API client.
        """
        self.api_key = api_key
        self.base_url = "https://www.googleapis.com/youtube/v3"

    def get_channel_stats(self, channel_id, part="snippet,statistics"):
        """
        Retrieves statistics for a given YouTube channel.
        """
        url = f"{self.base_url}/channels"
        params = {"part": part, "id": channel_id, "key": self.api_key}
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def get_channel_videos(self, channel_id, part="snippet", max_results=50):
        """
        Retrieves the most recent videos from a YouTube channel.
        """
        url = f"{self.base_url}/search"
        params = {
            "part": part,
            "channelId": channel_id,
            "maxResults": max_results,
            "order": "date",
            "key": self.api_key
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json().get("items", [])

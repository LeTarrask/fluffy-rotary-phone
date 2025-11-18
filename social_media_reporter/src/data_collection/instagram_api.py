# social_media_reporter/src/data_collection/instagram_api.py
import requests

class InstagramAPI:
    """
    A client for interacting with the Instagram Basic Display API.
    """

    def __init__(self, client_id, client_secret, access_token):
        """
        Initializes the Instagram API client.
        """
        self.client_id = client_id
        self.client_secret = client_secret
        self.access_token = access_token
        self.base_url = "https://graph.instagram.com"

    def get_user_profile(self, user_id="me", fields="id,username"):
        """
        Retrieves the user's profile information.
        """
        url = f"{self.base_url}/{user_id}"
        params = {"fields": fields, "access_token": self.access_token}
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def get_user_media(self, user_id="me", fields="id,caption,media_type,media_url,thumbnail_url,timestamp,like_count,comments_count"):
        """
        Retrieves the user's media.
        """
        url = f"{self.base_url}/{user_id}/media"
        params = {"fields": fields, "access_token": self.access_token}
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json().get("data", [])

# social_media_reporter/src/data_collection/facebook_api.py
import requests

class FacebookAPI:
    """
    A client for interacting with the Facebook Graph API.
    """
    API_VERSION = "v24.0"

    def __init__(self, access_token):
        """
        Initializes the Facebook API client.
        """
        self.access_token = access_token
        self.base_url = f"https://graph.facebook.com/{self.API_VERSION}"

    def get_page_info(self, page_id, fields="id,name,fan_count"):
        """
        Retrieves information about a Facebook Page.
        """
        url = f"{self.base_url}/{page_id}"
        params = {"fields": fields, "access_token": self.access_token}
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def get_page_posts(self, page_id, fields="id,message,created_time,permalink_url,full_picture,likes.summary(true),comments.summary(true)", limit=100):
        """
        Retrieves the most recent posts from a Facebook Page.
        """
        url = f"{self.base_url}/{page_id}/posts"
        params = {"fields": fields, "limit": limit, "access_token": self.access_token}
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json().get("data", [])

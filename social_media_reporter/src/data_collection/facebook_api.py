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

        Args:
            access_token (str): The Page Access Token.
        """
        self.access_token = access_token
        self.base_url = f"https://graph.facebook.com/{self.API_VERSION}"

    def get_page_info(self, page_id, fields="id,name,fan_count"):
        """
        Retrieves information about a Facebook Page.

        Args:
            page_id (str): The ID of the Facebook Page.
            fields (str): A comma-separated string of fields to retrieve.

        Returns:
            dict: The Page's information.
        """
        url = f"{self.base_url}/{page_id}"
        params = {
            "fields": fields,
            "access_token": self.access_token
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def get_page_posts(self, page_id, fields="id,message,created_time,permalink_url", limit=100):
        """
        Retrieves the most recent posts from a Facebook Page.

        Args:
            page_id (str): The ID of the Facebook Page.
            fields (str): A comma-separated string of post fields to retrieve.
            limit (int): The number of posts to retrieve.

        Returns:
            list: A list of post items.
        """
        url = f"{self.base_url}/{page_id}/posts"
        params = {
            "fields": fields,
            "access_token": self.access_token,
            "limit": limit
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json().get("data", [])

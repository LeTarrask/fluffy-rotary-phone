# social_media_reporter/src/data_collection/instagram_api.py
import requests

class InstagramAPI:
    """
    A client for interacting with the Instagram Basic Display API.
    """

    def __init__(self, client_id, client_secret):
        """
        Initializes the Instagram API client.

        Args:
            client_id (str): The Instagram client ID.
            client_secret (str): The Instagram client secret.
        """
        self.client_id = client_id
        self.client_secret = client_secret
        self.base_url = "https://graph.instagram.com"

    def get_user_profile(self, access_token, user_id="me", fields="id,username"):
        """
        Retrieves the user's profile information.

        Args:
            access_token (str): The user's access token.
            user_id (str): The ID of the user to retrieve. Defaults to "me".
            fields (str): A comma-separated string of fields to retrieve.

        Returns:
            dict: The user's profile information.
        """
        url = f"{self.base_url}/{user_id}"
        params = {
            "fields": fields,
            "access_token": access_token
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def get_user_media(self, access_token, user_id="me", fields="id,caption,media_type,media_url,timestamp"):
        """
        Retrieves the user's media.

        Args:
            access_token (str): The user's access token.
            user_id (str): The ID of the user to retrieve media for. Defaults to "me".
            fields (str): A comma-separated string of fields to retrieve for each media item.

        Returns:
            list: A list of media items.
        """
        url = f"{self.base_url}/{user_id}/media"
        params = {
            "fields": fields,
            "access_token": access_token
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json().get("data", [])

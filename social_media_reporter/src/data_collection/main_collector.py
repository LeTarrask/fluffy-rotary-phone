# social_media_reporter/src/data_collection/main_collector.py
from ..utils.config import load_brands, load_competitors, load_api_credentials
from ..core.database import insert_metric
from .instagram_api import InstagramAPI
from . import facebook, youtube, tiktok # Keep other placeholders for now
import datetime

def _process_instagram_data(brand_id, client, access_token, account_id):
    """Fetches, processes, and stores data from the Instagram API."""
    print(f"Fetching Instagram data for {account_id}...")
    try:
        # The Basic Display API does not provide follower counts.
        # We can still fetch the username for logging purposes.
        profile = client.get_user_profile(access_token=access_token, user_id=account_id, fields="id,username")
        print(f"  - Processing media for user: {profile.get('username', account_id)}")

        media = client.get_user_media(access_token=access_token, user_id=account_id, fields="id,like_count,comments_count")

        # Store media metrics
        for item in media:
            if 'like_count' in item:
                insert_metric(
                    brand_id=brand_id,
                    platform='instagram',
                    metric_date=datetime.date.today().isoformat(),
                    metric_name='likes',
                    metric_value=item['like_count'],
                    related_id=item['id'],
                    data_source='instagram_api'
                )
            if 'comments_count' in item:
                insert_metric(
                    brand_id=brand_id,
                    platform='instagram',
                    metric_date=datetime.date.today().isoformat(),
                    metric_name='comments',
                    metric_value=item['comments_count'],
                    related_id=item['id'],
                    data_source='instagram_api'
                )
        print(f"  - Processed {len(media)} media items.")

    except Exception as e:
        print(f"ERROR: Could not fetch Instagram data for {account_id}: {e}")

def _fetch_direct_data(brand_id, accounts, clients):
    """Fetches, processes, and stores data from direct APIs."""
    print(f"Fetching direct API data for {brand_id}...")

    # Instagram
    if 'instagram' in accounts and 'instagram' in clients:
        # TODO: A real application needs a robust way to manage access tokens.
        # This is a placeholder. The token should be stored securely.
        access_token = clients['instagram'].get('access_token', 'YOUR_PLACEHOLDER_ACCESS_TOKEN')
        _process_instagram_data(brand_id, clients['instagram']['client'], access_token, accounts['instagram'])

    # Facebook
    if 'facebook' in accounts:
        fb_data = facebook.get_facebook_data(accounts['facebook'])
        # TODO: Process and store fb_data

    # YouTube
    if 'youtube' in accounts:
        yt_data = youtube.get_youtube_data(accounts['youtube'])
        # TODO: Process and store yt_data

    # TikTok
    if 'tiktok' in accounts:
        tt_data = tiktok.get_tiktok_data(accounts['tiktok'])
        # TODO: Process and store tt_data

def run_collection():
    """
    Main orchestrator for the data collection process.
    """
    print("Starting data collection process...")

    # Load configurations
    brands = load_brands() or {}
    competitors = load_competitors() or {}
    api_credentials = load_api_credentials() or {}

    # Initialize API clients
    clients = {}
    if 'instagram' in api_credentials:
        ig_creds = api_credentials['instagram']
        clients['instagram'] = {
            'client': InstagramAPI(ig_creds.get('client_id'), ig_creds.get('client_secret')),
            'access_token': ig_creds.get('access_token') # Assumes token is in config
        }

    # Process client brands
    for brand_id, config in brands.items():
        _fetch_direct_data(brand_id, config.get('accounts', {}), clients)

    # Process competitors (always use direct APIs)
    for competitor_id, accounts in competitors.items():
        _fetch_direct_data(competitor_id, accounts, clients)

    print("Data collection process finished.")

if __name__ == '__main__':
    run_collection()

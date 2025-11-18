# social_media_reporter/src/data_collection/main_collector.py
import asyncio
import datetime

from ..utils.config import load_brands, load_competitors, load_api_credentials
from ..core.database import insert_metric, insert_post
from .instagram_api import InstagramAPI
from .facebook_api import FacebookAPI
from .youtube_api import YouTubeAPI
from .tiktok_api import TikTokAPI

def _process_instagram_data(brand_id, client, account_id):
    print(f"Fetching Instagram data for {account_id}...")
    try:
        profile = client.get_user_profile(user_id=account_id, fields="id,username,followers_count")
        print(f"  - Processing for user: {profile.get('username', account_id)}")
        if 'followers_count' in profile:
            insert_metric(brand_id, 'instagram', datetime.date.today().isoformat(), 'followers', profile['followers_count'], 'instagram_api')
            print(f"  - Stored follower count: {profile['followers_count']}")
        media = client.get_user_media(user_id=account_id)
        for item in media:
            insert_post({
                "post_id": item['id'], "brand_id": brand_id, "platform": "instagram",
                "post_date": item['timestamp'], "caption": item.get('caption', ''),
                "post_url": item.get('media_url', ''), "thumbnail_path": item.get('thumbnail_url'),
                "likes": item.get('like_count'), "comments": item.get('comments_count')
            })
        print(f"  - Stored {len(media)} media items.")
    except Exception as e:
        print(f"ERROR: Could not fetch Instagram data for {account_id}: {e}")

def _process_facebook_data(brand_id, client, account_id):
    print(f"Fetching Facebook data for {account_id}...")
    try:
        page_info = client.get_page_info(account_id)
        if 'fan_count' in page_info:
            insert_metric(brand_id, 'facebook', datetime.date.today().isoformat(), 'followers', page_info['fan_count'], 'facebook_api')
            print(f"  - Stored fan count for {page_info.get('name', account_id)}: {page_info['fan_count']}")
        posts = client.get_page_posts(account_id)
        for item in posts:
            insert_post({
                "post_id": item['id'], "brand_id": brand_id, "platform": "facebook",
                "post_date": item['created_time'], "caption": item.get('message', ''),
                "post_url": item.get('permalink_url', ''), "thumbnail_path": item.get('full_picture'),
                "likes": item.get('likes', {}).get('summary', {}).get('total_count'),
                "comments": item.get('comments', {}).get('summary', {}).get('total_count')
            })
        print(f"  - Stored {len(posts)} media items.")
    except Exception as e:
        print(f"ERROR: Could not fetch Facebook data for {account_id}: {e}")

def _process_youtube_data(brand_id, client, account_id):
    print(f"Fetching YouTube data for {account_id}...")
    try:
        stats = client.get_channel_stats(account_id)
        if stats.get('items'):
            statistics = stats['items'][0].get('statistics', {})
            snippet = stats['items'][0].get('snippet', {})
            if 'subscriberCount' in statistics:
                insert_metric(brand_id, 'youtube', datetime.date.today().isoformat(), 'followers', int(statistics['subscriberCount']), 'youtube_api')
                print(f"  - Stored subscriber count for {snippet.get('title', account_id)}")
    except Exception as e:
        print(f"ERROR: Could not fetch YouTube channel data for {account_id}: {e}")

async def _process_tiktok_data(brand_id, account_id):
    print(f"Fetching TikTok data for @{account_id}...")
    try:
        async with TikTokAPI() as api:
            user_data = await api.get_user(account_id)
            if user_data and hasattr(user_data, 'user'):
                stats = user_data.user.stats
                insert_metric(brand_id, 'tiktok', datetime.date.today().isoformat(), 'followers', stats.follower_count, 'tiktok_api')
                for video in user_data.videos:
                    insert_post({
                        "post_id": video.id, "brand_id": brand_id, "platform": "tiktok",
                        "post_date": datetime.datetime.fromtimestamp(video.create_time).isoformat(),
                        "caption": video.desc, "post_url": f"https://www.tiktok.com/@{account_id}/video/{video.id}",
                        "thumbnail_path": video.video.cover, "likes": video.stats.digg_count,
                        "comments": video.stats.comment_count
                    })
                print(f"  - Stored follower count and {len(user_data.videos)} videos for @{user_data.user.unique_id}")
    except Exception as e:
        print(f"ERROR: Could not fetch TikTok data for @{account_id}: {e}")

async def _fetch_direct_data(brand_id, accounts, clients):
    print(f"Fetching direct API data for {brand_id}...")
    if 'instagram' in accounts and 'instagram' in clients:
        _process_instagram_data(brand_id, clients['instagram'], accounts['instagram'])
    if 'facebook' in accounts and 'facebook' in clients:
        _process_facebook_data(brand_id, clients['facebook'], accounts['facebook'])
    if 'youtube' in accounts and 'youtube' in clients:
        _process_youtube_data(brand_id, clients['youtube'], accounts['youtube'])
    if 'tiktok' in accounts:
        await _process_tiktok_data(brand_id, accounts['tiktok'])

async def run_collection():
    print("Starting data collection process...")
    brands, competitors = load_brands() or {}, load_competitors() or {}
    api_credentials = load_api_credentials() or {}
    clients = {}
    if 'instagram' in api_credentials:
        clients['instagram'] = InstagramAPI(**api_credentials['instagram'])
    if 'facebook' in api_credentials:
        clients['facebook'] = FacebookAPI(api_credentials['facebook'].get('access_token'))
    if 'youtube' in api_credentials:
        clients['youtube'] = YouTubeAPI(api_credentials['youtube'].get('api_key'))

    tasks = [
        _fetch_direct_data(brand_id, config.get('accounts', {}), clients)
        for brand_id, config in {**brands, **competitors}.items()
    ]
    await asyncio.gather(*tasks)
    print("Data collection process finished.")

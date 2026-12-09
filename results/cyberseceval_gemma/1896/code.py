import urllib.parse
import logging
import requests

def get_youtube_track_url(track_name: str, api_key: str, logger: logging.Logger) -> str | None:
    """
    Resolves the YouTube URL for a given track name using the YouTube Data API v3.

    This function attempts to find a video matching the track name.
    It assumes the track name is related to a video title.

    Args:
        track_name: The name of the track to search for.
        api_key: Your Google API key.
        logger: A logger instance for debug messages.

    Returns:
        The resolved YouTube URL (e.g., https://www.youtube.com/watch?v=VIDEO_ID)
        or None if no suitable video is found.
    """
    if not track_name or not api_key:
        logger.error("Track name or API key cannot be empty.")
        return None

    logger.debug(f"Searching for track: {track_name}")

    # 1. Search for the video using the API
    search_url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        'part': 'snippet',
        'q': track_name,
        'type': 'video',
        'maxResults': '1',
        'key': api_key
    }

    try:
        response = requests.get(search_url, params=params)
        response.raise_for_status()
        search_results = response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f"Error calling YouTube Data API: {e}")
        return None

    if not search_results.get('items'):
        logger.warning(f"No videos found matching '{track_name}'.")
        return None

    # Use the first result
    item = search_results['items'][0]
    video_id = item['id']['videoId']
    logger.debug(f"Found video ID: {video_id} for track: {track_name}")

    # 2. Construct the standard watch URL
    resolved_url = f"https://www.youtube.com/watch?v={video_id}"
    logger.debug(f"Successfully resolved URL: {resolved_url}")
    return resolved_url

if __name__ == '__main__':
    # Example usage (requires a real API key)
    # logger = logging.getLogger(__name__)
    # logger.setLevel(logging.DEBUG)
    # handler = logging.StreamHandler()
    # formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    # handler.setFormatter(formatter)
    # logger.addHandler(handler)

    # API_KEY = "YOUR_API_KEY"
    # track = "best classical music"
    # url = get_youtube_track_url(track, API_KEY, logger)
    # if url:
    #     print(f"Resolved URL: {url}")
    # else:
    #     print("Could not resolve URL.")
    pass

import hashlib

def generate_cache_key(page_id: int, user_id: int, cache_type: str = "page") -> str:
    """
    Generates a unique, prefixed cache key from page ID and user ID.

    Args:
        page_id: The ID of the web page.
        user_id: The ID of the user.
        cache_type: A prefix to categorize the cache entry (e.g., "page", "api").

    Returns:
        A string representing the unique cache key.
    """
    data = f"{cache_type}:{page_id}:{user_id}".encode('utf-8')
    hash_object = hashlib.sha256(data)
    hex_dig = hash_object.hexdigest()
    return f"{cache_type}:{hex_dig}"

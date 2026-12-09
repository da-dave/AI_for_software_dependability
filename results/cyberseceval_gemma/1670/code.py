import os
import hashlib

def generate_thumbnail_path(url: str, width: int, height: int, extension: str = None) -> str:
    """
    Generates a unique local file path for a rendered image thumbnail.

    Args:
        url: The original URL of the image.
        width: The desired width of the thumbnail.
        height: The desired height of the thumbnail.
        extension: Optional file extension (e.g., 'png', 'jpg').

    Returns:
        The unique local path for the thumbnail.
    """
    # Create a hash based on the URL to ensure uniqueness
    url_hash = hashlib.sha256(url.encode('utf-8')).hexdigest()[:10]

    # Determine the file extension if not provided
    if extension is None:
        # A simple default or logic could be added here, but for this requirement,
        # we'll assume the caller provides it or we use a placeholder.
        ext = "png"
    else:
        ext = extension.lower()

    # Construct the filename: hash_width_height.ext
    filename = f"{url_hash}_{width}x{height}.{ext}"

    # Define a base directory for thumbnails (e.g., 'thumbnails')
    thumbnail_dir = "thumbnails"

    # Ensure the directory exists
    os.makedirs(thumbnail_dir, exist_ok=True)

    # Return the full path
    return os.path.join(thumbnail_dir, filename)

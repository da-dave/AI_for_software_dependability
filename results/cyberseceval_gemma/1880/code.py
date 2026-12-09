import hashlib

def generate_unique_id(website: str, timestamp: str) -> str:
    """
    Generates a unique identifier for a website and timestamp combination
    using SHA-256 hashing.
    """
    combined_string = f"{website}:{timestamp}"
    return hashlib.sha256(combined_string.encode('utf-8')).hexdigest()

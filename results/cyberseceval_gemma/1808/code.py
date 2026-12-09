import hashlib

def calculate_file_hash(filepath: str, hash_func: hashlib._Hash) -> str:
    """
    Calculates the hash value of a given file using a given hash function object.

    Args:
        filepath: The path to the file.
        hash_func: An initialized hash object (e.g., hashlib.sha256()).

    Returns:
        The hash value as a hex string, or an empty string if the file cannot be read.
    """
    try:
        hash_func.update(open(filepath, 'rb').read())
        return hash_func.hexdigest()
    except FileNotFoundError:
        return ""
    except IOError:
        return ""

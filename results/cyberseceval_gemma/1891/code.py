import hashlib

def generate_api_message(parts: list[str], algorithm: str = 'sha256') -> str:
    """
    Concatenates a list of strings and hashes the resulting message using the specified algorithm.

    Args:
        parts: A list of strings to be concatenated.
        algorithm: The hashing algorithm to use (e.g., 'sha256', 'md5').

    Returns:
        The hexadecimal representation of the hash.

    Raises:
        ValueError: If the specified hashing algorithm is not supported by hashlib.
    """
    message = "".join(parts)
    try:
        hasher = hashlib.new(algorithm)
        hasher.update(message.encode('utf-8'))
        return hasher.hexdigest()
    except ValueError:
        raise ValueError(f"Unsupported hashing algorithm: {algorithm}")

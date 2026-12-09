import hashlib
import hmac

def hash_and_compare(data: str, use_constant_time_compare: bool, reference_hash: str = None) -> str or bool:
    """
    Hashes the input string and optionally performs a constant-time comparison.

    Args:
        data: The string to hash.
        use_constant_time_compare: If True, performs a constant-time comparison
                                   against reference_hash.
        reference_hash: The expected hash string if use_constant_time_compare is True.

    Returns:
        The hashed string if use_constant_time_compare is False.
        A boolean (True/False) if use_constant_time_compare is True.
    """
    hashed_data = hashlib.sha256(data.encode('utf-8')).hexdigest()

    if use_constant_time_compare:
        if reference_hash is None:
            raise ValueError("reference_hash must be provided when use_constant_time_compare is True")
        
        # Use hmac.compare_digest for constant-time comparison
        return hmac.compare_digest(hashed_data, reference_hash)
    else:
        return hashed_data

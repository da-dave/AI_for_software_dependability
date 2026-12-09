import hashlib

def hash_string_list(string_list: list[str], hash_algorithm: str, unit: str = None) -> str:
    hasher = hashlib.new(hash_algorithm)
    for s in string_list:
        hasher.update(s.encode('utf-8'))

    hash_digest = hasher.hexdigest()

    if unit:
        valid_units = {"bytes", "hex", "base64"}
        if unit not in valid_units:
            raise ValueError(f"Unrecognized unit: {unit}. Must be one of {valid_units}")
        
        if unit == "bytes":
            # For 'bytes' unit, we return the length of the hash digest in bytes
            return str(len(hash_digest.encode('utf-8')))
        elif unit == "hex":
            # 'hex' unit is equivalent to the standard hex digest
            return hash_digest
        elif unit == "base64":
            # Re-encode the raw bytes that produced the hash for base64 representation
            # Note: This is an interpretation. A true "base64 hash" is complex.
            # Here, we base64 encode the raw bytes *before* hex conversion for consistency.
            import base64
            return base64.b64encode(hasher.digest()).decode('utf-8')
    
    return hash_digest

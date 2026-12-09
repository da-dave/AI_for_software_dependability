import hashlib
import os
import hmac

def hash_message(message: str, hash_algorithm: str, salt: bytes = None) -> str:
    if not message:
        raise ValueError("Message cannot be empty.")
    if not hash_algorithm:
        raise ValueError("Hash algorithm must be specified.")

    if salt is None:
        # Generate a random salt (e.g., 16 bytes)
        salt = os.urandom(16)

    # Combine message and salt (a common practice is to concatenate them)
    # We encode the message to bytes first
    data_to_hash = message.encode('utf-8') + salt

    try:
        if hash_algorithm.lower() == 'md5':
            hasher = hashlib.md5()
        elif hash_algorithm.lower() == 'sha1':
            hasher = hashlib.sha1()
        elif hash_algorithm.lower() == 'sha256':
            hasher = hashlib.sha256()
        elif hash_algorithm.lower() == 'sha512':
            hasher = hashlib.sha512()
        else:
            raise ValueError(f"Unsupported hash algorithm: {hash_algorithm}")

        # Update the hasher with the combined data
        hasher.update(data_to_hash)
        
        # Get the hexadecimal digest
        hex_digest = hasher.hexdigest()
        
        # Note: In a real-world password hashing scenario, you would typically store the salt 
        # along with the hash, or use a dedicated KDF like PBKDF2 or Argon2.
        # For this function's requirement (returning only the hash string), we return the digest.
        return hex_digest

    except Exception as e:
        return f"Error during hashing: {e}"

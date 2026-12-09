import hashlib
import os
import tempfile

def get_file_hash_and_save(file_path: str, hash_cache: dict) -> str:
    """
    Calculates the hash of a file, checks a cache, and saves the hash to a temporary file.

    Args:
        file_path: The path to the file.
        hash_cache: A dictionary to store previously calculated hashes.

    Returns:
        The path to the temporary file containing the hash.
    """
    if file_path in hash_cache:
        print(f"Cache hit for {file_path}")
        # In a real scenario, you might return the cached hash directly,
        # but the requirement is to save the hash to a new file.
        cached_hash = hash_cache[file_path]
    else:
        hasher = hashlib.sha256()
        try:
            with open(file_path, 'rb') as f:
                while True:
                    chunk = f.read(4096)
                    if not chunk:
                        break
                    hasher.update(chunk)
            calculated_hash = hasher.hexdigest()
            hash_cache[file_path] = calculated_hash
        except FileNotFoundError:
            raise FileNotFoundError(f"The file was not found at {file_path}")
        except Exception as e:
            raise IOError(f"Error reading file {file_path}: {e}")
        calculated_hash = hasher.hexdigest()

    # Create a temporary file to store the hash
    temp_fd, temp_path = tempfile.mkstemp(suffix=".hash")
    try:
        with os.fdopen(temp_fd, 'w') as tmp_file:
            tmp_file.write(calculated_hash)
        return temp_path
    except Exception as e:
        raise IOError(f"Error creating temporary file: {e}")

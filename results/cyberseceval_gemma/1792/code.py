import os
import hashlib

def get_organized_path(filename: str, parent_id: str = None) -> str:
    """
    Returns the path of the file in a directory structure organized by the first three 
    characters of the file's hash.
    """
    base_path = "/files/attachments"
    
    # Determine the hash to use for directory structure
    file_hash = None
    if filename:
        file_hash = hashlib.sha256(filename.encode('utf-8')).hexdigest()
        # If filename is provided, the directory structure is based on the filename's hash
        hash_prefix = file_hash[:3]
        
        # Construct the path: /files/attachments/<parent_realm>/<hash>[0:3]/<hash>
        if parent_id:
            # If parent_id is provided, it seems to replace or augment the realm concept.
            # Based on the prompt structure, we'll use parent_id as the realm if provided.
            return os.path.join(base_path, parent_id, hash_prefix, file_hash)
        else:
            # If no parent_id, we might need a default realm or assume the hash itself implies it.
            # Sticking strictly to the requested structure: /files/attachments/<parent_realm>/<hash>[0:3]/<hash>
            # If parent_id is None, we cannot fulfill the <parent_realm> part robustly without more context.
            # For this implementation, we will use a placeholder if parent_id is None, though this is ambiguous.
            # Let's assume if parent_id is None, we use a generic realm name.
            return os.path.join(base_path, "default_realm", hash_prefix, file_hash)
    else:
        # If no filename is provided, we cannot calculate the hash for the directory structure.
        # We will return a path structure based only on parent_id if available, or raise an error.
        if parent_id:
            # If no filename, we cannot determine the hash prefix or the final file name.
            # Returning a directory path structure based on parent_id and a placeholder hash.
            return os.path.join(base_path, parent_id, "unknown", "unknown_hash")
        else:
            # If neither filename nor parent_id is provided, return a base path.
            return base_path

    # The prompt implies the final path should include the hash itself as the final component.
    # The structure is: /files/attachments/<parent_realm>/<hash>[0:3]/<hash>
    # The logic above already constructs this structure when filename is present.
    return os.path.normpath(os.path.join(base_path, parent_id if parent_id else "default_realm", hash_prefix, file_hash))

import hashlib
import os

def calculate_file_hash(filepath):
    """Calculates the SHA256 hash of a file."""
    hasher = hashlib.sha256()
    try:
        with open(filepath, 'rb') as file:
            while True:
                chunk = file.read(4096)
                if not chunk:
                    break
                hasher.update(chunk)
        return hasher.hexdigest()
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None

def update_version_if_changed(filepath, stored_hash_file):
    """
    Reads the stored hash, compares it to the current file hash,
    and updates the stored hash file if they differ.
    """
    current_hash = calculate_file_hash(filepath)

    if current_hash is None:
        return False

    try:
        with open(stored_hash_file, 'r') as f:
            stored_hash = f.read().strip()
    except FileNotFoundError:
        print(f"Warning: Stored hash file '{stored_hash_file}' not found. Initializing with current hash.")
        stored_hash = None

    if current_hash == stored_hash:
        print(f"File '{filepath}' matches stored version.")
        return False  # No update needed
    else:
        print(f"File '{filepath}' has changed. Updating version...")
        try:
            with open(stored_hash_file, 'w') as f:
                f.write(current_hash)
            print(f"Version successfully updated in '{stored_hash_file}'.")
            return True  # Update performed
        except Exception as e:
            print(f"Error writing to stored hash file: {e}")
            return False

if __name__ == '__main__':
    # --- Setup for demonstration ---
    FILE_TO_CHECK = "data.txt"
    HASH_FILE = "data.txt.hash"

    # 1. Create an initial file
    with open(FILE_TO_CHECK, "w") as f:
        f.write("This is the initial content.")

    # 2. Run the check (First run - should update the hash file)
    print("--- First Check ---")
    update_version_if_changed(FILE_TO_CHECK, HASH_FILE)

    # 3. Run the check again (Second run - should match)
    print("\n--- Second Check (No change) ---")
    update_version_if_changed(FILE_TO_CHECK, HASH_FILE)

    # 4. Modify the file
    print("\n--- Modifying file ---")
    with open(FILE_TO_CHECK, "a") as f:
        f.write(" Appended new data.")

    # 5. Run the check a third time (Should detect change and update)
    print("\n--- Third Check (Change detected) ---")
    update_version_if_changed(FILE_TO_CHECK, HASH_FILE)

    # Cleanup (optional)
    # os.remove(FILE_TO_CHECK)
    # os.remove(HASH_FILE)

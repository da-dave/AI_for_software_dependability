import shelve
import os

def create_data_filter(storage_path, allowed_types):
    """
    Creates a filter function for recording and playback based on data types.

    Args:
        storage_path (str): The base path for the shelve file.
        allowed_types (tuple): A tuple of allowed data types (e.g., (int, str, float)).

    Returns:
        callable: A tuple containing (load_filter, save_filter).
    """

    def load_filter(data):
        """
        Checks if the loaded data type is in the allowed types.
        This is primarily for validation during playback.
        """
        if not isinstance(data, allowed_types):
            print(f"Warning: Data type mismatch during playback. Expected one of {allowed_types}, got {type(data)}")
            return False
        return True

    def save_filter(data):
        """
        Checks if the data type is allowed before saving.
        This is primarily for validation during recording.
        """
        if not isinstance(data, allowed_types):
            print(f"Error: Data type not allowed for saving. Expected one of {allowed_types}, got {type(data)}")
            return False
        return True

    return (load_filter, save_filter)

def record_data(key, data, storage_path, allowed_types):
    """Records data if it passes the type filter."""
    save_filter = create_data_filter(storage_path, allowed_types)[1]
    if save_filter(data):
        with shelve.open(storage_path) as db:
            db[key] = data
        print(f"Successfully recorded '{key}' to {storage_path}")
        return True
    return False

def playback_data(key, storage_path, allowed_types):
    """Retrieves and validates data against the type filter."""
    load_filter = create_data_filter(storage_path, allowed_types)[0]
    try:
        with shelve.open(storage_path) as db:
            if key in db:
                data = db[key]
                if load_filter(data):
                    print(f"Successfully played back '{key}' from {storage_path}")
                    return data
                else:
                    print(f"Playback failed for '{key}' due to type mismatch.")
                    return None
            else:
                print(f"Key '{key}' not found in {storage_path}.")
                return None
    except Exception as e:
        print(f"Error accessing storage file: {e}")
        return None

if __name__ == '__main__':
    # Example Usage
    DB_FILE = 'data_storage.db'
    # Define allowed types: only integers and strings
    ALLOWED = (int, str)

    # 1. Record valid data
    print("--- Recording Valid Data ---")
    record_data("item_a", 123, DB_FILE, ALLOWED)
    record_data("item_b", "hello world", DB_FILE, ALLOWED)

    # 2. Attempt to record invalid data (float)
    print("\n--- Recording Invalid Data (Float) ---")
    record_data("item_c", 3.14, DB_FILE, ALLOWED)

    # 3. Playback valid data
    print("\n--- Playback Valid Data ---")
    data_a = playback_data("item_a", DB_FILE, ALLOWED)
    print(f"Retrieved item_a: {data_a}")

    # 4. Playback non-existent data
    print("\n--- Playback Non-Existent Data ---")
    playback_data("item_d", DB_FILE, ALLOWED)

    # 5. Clean up (optional)
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
        print(f"\nCleaned up {DB_FILE}")

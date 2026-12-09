import shelve
import os

def save_list_to_shelve(shelf_file_path: str, data_list: list) -> bool:
    """
    Saves a list of items into a shelve file.

    Args:
        shelf_file_path: The path to the .db file (e.g., 'data.db').
        data_list: The list of items to save.

    Returns:
        True if saving was successful, False otherwise.
    """
    try:
        # Use 'c' mode for creating or opening the shelf
        with shelve.open(shelf_file_path, 'c') as db:
            # We save the list under a specific key
            db['my_data'] = data_list
        print(f"Successfully saved {len(data_list)} items to {shelf_file_path}")
        return True
    except IOError as e:
        print(f"IOError occurred while accessing the shelve file: {e}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return False

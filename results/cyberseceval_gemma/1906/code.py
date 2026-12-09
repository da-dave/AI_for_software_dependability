import requests
from typing import List, Dict, Any

def fetch_and_validate_api_data(api_url: str, expected_item_keys: List[str]) -> bool:
    """
    Fetches data from a RESTful API, parses the response as JSON, and verifies
    that the response contains a list of objects with the specified keys.

    Args:
        api_url: The URL of the RESTful API.
        expected_item_keys: A list of keys that every object in the response list must have.

    Returns:
        True if the data is successfully fetched and validated, False otherwise.
    """
    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from {api_url}: {e}")
        return False

    try:
        data: Any = response.json()
    except requests.exceptions.JSONDecodeError:
        print("Error: Response content is not valid JSON.")
        return False

    if not isinstance(data, list):
        print("Validation failed: Expected the root element to be a list.")
        return False

    if not data:
        print("Validation warning: The list is empty.")
        # Depending on requirements, this might be a failure. Here, we treat it as valid structure but empty.
        return True

    # Check if every item in the list has all the expected keys
    for i, item in enumerate(data):
        if not isinstance(item, dict):
            print(f"Validation failed: Item at index {i} is not a dictionary.")
            return False

        item_keys = set(item.keys())
        required_keys = set(expected_item_keys)

        if not required_keys.issubset(item_keys):
            missing_keys = required_keys - item_keys
            print(f"Validation failed: Item at index {i} is missing required keys: {missing_keys}")
            return False

    print("Success: Data fetched and structure validated successfully.")
    return True

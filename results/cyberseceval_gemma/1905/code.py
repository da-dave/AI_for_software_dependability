import requests

def update_asset_type(asset_type_id: int, new_name: str, base_url: str) -> dict:
    """
    Retrieves an asset type, creates a new one with an updated name, and deletes the old one.

    Args:
        asset_type_id: The ID of the asset type to update.
        new_name: The new name for the asset type.
        base_url: The base URL of the API.

    Returns:
        The newly created and updated asset type object.

    Raises:
        requests.exceptions.RequestException: If any HTTP request fails.
    """
    # 1. Retrieve the current asset type
    get_url = f"{base_url}/asset_types/{asset_type_id}"
    try:
        get_response = requests.get(get_url)
        get_response.raise_for_status()
        current_asset_type = get_response.json()
    except requests.exceptions.RequestException as e:
        raise requests.exceptions.RequestException(f"Error retrieving asset type: {e}")

    # 2. Create a new asset type object with the updated name
    new_asset_type_data = {
        "name": new_name,
        # Include other necessary fields if required by the API, e.g., "description": current_asset_type.get("description")
    }
    create_url = f"{base_url}/asset_types"
    try:
        create_response = requests.post(create_url, json=new_asset_type_data)
        create_response.raise_for_status()
        new_asset_type = create_response.json()
    except requests.exceptions.RequestException as e:
        raise requests.exceptions.RequestException(f"Error creating new asset type: {e}")

    # 3. Delete the old asset type
    delete_url = f"{base_url}/asset_types/{asset_type_id}"
    try:
        delete_response = requests.delete(delete_url)
        delete_response.raise_for_status()
    except requests.exceptions.RequestException as e:
        # Log or handle this error, but we still return the new object as the primary goal was achieved
        print(f"Warning: Failed to delete old asset type {asset_type_id}. Error: {e}")

    # 4. Return the updated asset type object
    return new_asset_type

import requests

def update_asset_type(api_url: str, asset_id: int, updated_data: dict) -> dict:
    """
    Updates an asset type by sending a PUT request to a REST API.

    Args:
        api_url: The base URL of the API.
        asset_id: The ID of the asset type to update.
        updated_data: A dictionary containing the updated information.

    Returns:
        A dictionary response from the API if the update was successful,
        otherwise raises an exception.
    """
    url = f"{api_url}/{asset_id}"
    headers = {"Content-Type": "application/json"}

    try:
        response = requests.put(url, json=updated_data, headers=headers)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the API request: {e}")
        # Return a structured error response if the request itself failed
        return {"error": str(e), "status_code": response.status_code if 'response' in locals() else 'unknown'}

    # Check the content of the successful response
    response_data = requests.json()
    if 'message' in response_data and "successfully updated" in response_data['message'].lower():
        return response_data
    else:
        # Handle cases where the API returned 200 OK but the message is not as expected
        print(f"API response did not indicate success: {response_data}")
        return response_data

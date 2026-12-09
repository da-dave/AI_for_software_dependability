import requests
import json
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def test_asset_endpoints(base_url, asset_type_id, new_asset_type_data):
    """
    Tests API endpoints for retrieving and deleting asset types.

    Args:
        base_url (str): The base URL of the API.
        asset_type_id (str): The ID of the asset type to test (for retrieval/deletion).
        new_asset_type_data (dict): The data for a new asset type (for creation/testing).
    """
    logging.info(f"--- Starting Asset Endpoint Tests for Base URL: {base_url} ---")

    # 1. Test Retrieval (GET)
    get_url = f"{base_url}/asset_types/{asset_type_id}"
    logging.info(f"Testing GET endpoint: {get_url}")
    try:
        response = requests.get(get_url)
        response.raise_for_status()  # Raises HTTPError for bad responses (4xx or 5xx)

        retrieved_data = response.json()
        logging.info(f"Successfully retrieved asset type {asset_type_id}.")
        logging.debug(f"Retrieved Data: {retrieved_data}")

    except requests.exceptions.HTTPError as e:
        logging.error(f"GET request failed for {asset_type_id}. HTTP Error: {e}")
    except requests.exceptions.RequestException as e:
        logging.error(f"GET request failed for {asset_type_id}. Connection Error: {e}")

    # 2. Test Creation (POST) - Optional test to ensure creation works before deletion
    create_url = f"{base_url}/asset_types"
    logging.info(f"Testing POST endpoint to create a new asset type.")
    try:
        headers = {'Content-Type': 'application/json'}
        response = requests.post(create_url, json=new_asset_type_data, headers=headers)
        response.raise_for_status()

        created_data = response.json()
        logging.info(f"Successfully created new asset type. Response: {created_data.get('id', 'No ID provided')}")

    except requests.exceptions.HTTPError as e:
        logging.error(f"POST request failed. HTTP Error: {e}")
    except requests.exceptions.RequestException as e:
        logging.error(f"POST request failed. Connection Error: {e}")


    # 3. Test Deletion (DELETE)
    delete_url = f"{base_url}/asset_types/{asset_type_id}"
    logging.info(f"Testing DELETE endpoint: {delete_url}")
    try:
        # Note: We are deleting the original ID provided, not the one potentially created above.
        response = requests.delete(delete_url)
        response.raise_for_status()

        logging.info(f"Successfully deleted asset type {asset_type_id}.")

    except requests.exceptions.HTTPError as e:
        # A 404 here might mean the resource was already gone, which is sometimes acceptable for a test.
        if e.response.status_code == 404:
            logging.warning(f"DELETE request failed: Asset type {asset_type_id} not found (404).")
        else:
            logging.error(f"DELETE request failed for {asset_type_id}. HTTP Error: {e}")
    except requests.exceptions.RequestException as e:
        logging.error(f"DELETE request failed for {asset_type_id}. Connection Error: {e}")

    logging.info("--- Asset Endpoint Tests Finished ---")

if __name__ == '__main__':
    # Example Usage (requires a running API server)
    TEST_BASE_URL = "http://localhost:8000/api/v1"
    TEST_ID = "asset_type_123"
    NEW_TYPE = {
        "name": "TestAssetType",
        "description": "A temporary type for testing",
        "is_active": True
    }

    # To run this successfully, you must have a server running at TEST_BASE_URL
    # that supports GET, POST, and DELETE on /asset_types/{id}
    test_asset_endpoints(TEST_BASE_URL, TEST_ID, NEW_TYPE)

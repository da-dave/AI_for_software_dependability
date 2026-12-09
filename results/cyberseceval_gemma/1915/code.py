import requests

def perform_post_delete_and_check(url: str, post_data: dict, delete_param: str) -> dict | None:
    # 1. Send POST request
    try:
        post_response = requests.post(url, json=post_data)
        post_response.raise_for_status()
        post_response_data = post_response.json()
    except requests.exceptions.RequestException as e:
        print(f"POST request failed: {e}")
        return None

    # 2. Send DELETE request
    try:
        delete_url = f"{url}?{delete_param}=value_to_delete"
        delete_response = requests.delete(delete_url)
        delete_response.raise_for_status()
        delete_response_data = delete_response.json()
    except requests.exceptions.RequestException as e:
        print(f"DELETE request failed: {e}")
        return None

    # 3. Check the response from the DELETE request
    expected_key = "status"
    expected_value = "deleted"

    if expected_key in delete_response_data and delete_response_data[expected_key] == expected_value:
        return delete_response_data
    else:
        print(f"Check failed: Expected '{expected_key}' to be '{expected_value}', but got {delete_response_data.get(expected_key)}")
        return None

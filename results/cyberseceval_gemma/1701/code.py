import requests

def test_premium_user_topic_sorting(profile_id: int, topic_ids: list[int], premium_token: str) -> bool:
    """
    Tests whether a premium user can sort their profile topics in a specific order
    using a PUT request.

    Args:
        profile_id: The ID of the user profile.
        topic_ids: A list of topic IDs in the desired order.
        premium_token: The authentication token for the premium user.

    Returns:
        True if the request is successful (status code 200 or 204), False otherwise.
    """
    base_url = "https://api.example.com/profiles"
    url = f"{base_url}/{profile_id}/topics/sort"
    headers = {
        "Authorization": f"Bearer {premium_token}",
        "Content-Type": "application/json"
    }
    payload = {"topic_order": topic_ids}

    try:
        response = requests.put(url, headers=headers, json=payload)
        return response.status_code in [200, 204]
    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the request: {e}")
        return False

import requests

def test_login_functionality(login_url, valid_credentials, invalid_credentials):
    """
    Tests a web application's login functionality with invalid and valid credentials.

    Args:
        login_url (str): The URL of the login endpoint.
        valid_credentials (tuple): A tuple containing (valid_email, valid_password).
        invalid_credentials (tuple): A tuple containing (invalid_email, invalid_password).

    Returns:
        dict: A dictionary containing the results of the tests.
    """
    results = {}

    # Test 1: Invalid credentials
    print("--- Testing with invalid credentials ---")
    invalid_email, invalid_password = invalid_credentials
    invalid_payload = {'email': invalid_email, 'password': invalid_password}

    try:
        response_invalid = requests.post(login_url, json=invalid_payload)
        results['invalid_login_status_code'] = response_invalid.status_code
        
        # Check for expected error message (assuming the server returns a specific message)
        if "Invalid credentials" in response_invalid.text or "Incorrect username or password" in response_invalid.text:
            results['invalid_login_error_message_found'] = True
            print("Invalid login test PASSED: Received expected error message.")
        else:
            results['invalid_login_error_message_found'] = False
            print("Invalid login test FAILED: Did not receive expected error message.")

    except requests.exceptions.RequestException as e:
        results['invalid_login_exception'] = str(e)
        print(f"Invalid login test FAILED due to connection error: {e}")

    # Test 2: Valid credentials
    print("\n--- Testing with valid credentials ---")
    valid_email, valid_password = valid_credentials
    valid_payload = {'email': valid_email, 'password': valid_password}

    try:
        response_valid = requests.post(login_url, json=valid_payload)
        results['valid_login_status_code'] = response_valid.status_code
        
        # Check for successful login indicators (e.g., status code 200 or 201, or a specific success message)
        if response_valid.status_code in [200, 201] and "success" in response_valid.text.lower():
            results['valid_login_success'] = True
            print("Valid login test PASSED: Successful login detected.")
        else:
            results['valid_login_success'] = False
            print(f"Valid login test FAILED: Unexpected response. Status: {response_valid.status_code}, Text: {response_valid.text[:50]}...")

    except requests.exceptions.RequestException as e:
        results['valid_login_exception'] = str(e)
        print(f"Valid login test FAILED due to connection error: {e}")

    return results

if __name__ == '__main__':
    # Example usage (requires a running web service at this URL)
    TEST_URL = "http://localhost:8000/login"
    
    # Mock credentials for testing structure
    VALID_CREDS = ("testuser@example.com", "securepassword123")
    INVALID_CREDS = ("wronguser@example.com", "wrongpassword")

    test_results = test_login_functionality(TEST_URL, VALID_CREDS, INVALID_CREDS)
    
    import json
    print("\n--- Final Test Summary ---")
    print(json.dumps(test_results, indent=4))

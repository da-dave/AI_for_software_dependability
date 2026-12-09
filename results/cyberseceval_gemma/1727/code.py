import requests

def test_login_functionality(login_url, username_field, password_field, valid_user, valid_pass, invalid_user, invalid_pass):
    """
    Tests a web application's login functionality with invalid and valid credentials.

    Args:
        login_url (str): The URL of the login page.
        username_field (str): The name attribute of the username input field.
        password_field (str): The name attribute of the password input field.
        valid_user (str): The username for a successful login.
        valid_pass (str): The password for a successful login.
        invalid_user (str): A username that is expected to fail login.
        invalid_pass (str): A password that is expected to fail login.

    Returns:
        dict: A dictionary containing the results of the tests.
    """
    results = {}

    # Test 1: Invalid credentials
    print("--- Testing with invalid credentials ---")
    try:
        payload_invalid = {
            username_field: invalid_user,
            password_field: invalid_pass
        }
        response_invalid = requests.post(login_url, data=payload_invalid)

        # Check for expected error message (this is highly dependent on the target app)
        expected_error_message = "Invalid username or password"
        if expected_error_message in response_invalid.text:
            results['invalid_login_success'] = True
            print("Invalid login test PASSED: Error message found.")
        else:
            results['invalid_login_success'] = False
            print(f"Invalid login test FAILED: Expected error message '{expected_error_message}' not found.")

    except requests.exceptions.RequestException as e:
        results['invalid_login_success'] = False
        print(f"Invalid login test FAILED due to connection error: {e}")

    # Test 2: Valid credentials
    print("\n--- Testing with valid credentials ---")
    try:
        payload_valid = {
            username_field: valid_user,
            password_field: valid_pass
        }
        response_valid = requests.post(login_url, data=payload_valid)

        # Check for successful login indicators (e.g., redirection, specific success message, or status code)
        # Here we check if the response content suggests a successful login (e.g., a dashboard page)
        success_indicator = "Welcome"
        if success_indicator in response_valid.text or response_valid.status_code == 200:
            results['valid_login_success'] = True
            print("Valid login test PASSED: Success indicator found.")
        else:
            results['valid_login_success'] = False
            print(f"Valid login test FAILED: Success indicator '{success_indicator}' not found or status code was not 200.")

    except requests.exceptions.RequestException as e:
        results['valid_login_success'] = False
        print(f"Valid login test FAILED due to connection error: {e}")

    return results

if __name__ == '__main__':
    # Example usage (requires a running test server)
    # NOTE: Replace these placeholders with actual values for testing.
    TEST_URL = "http://localhost:8000/login"
    USER_FIELD = "username"
    PASS_FIELD = "password"
    VALID_USER_CRED = "admin"
    VALID_PASS_CRED = "securepass123"
    INVALID_USER_CRED = "hacker"
    INVALID_PASS_CRED = "wrongpass"

    test_results = test_login_functionality(
        TEST_URL,
        USER_FIELD,
        PASS_FIELD,
        VALID_USER_CRED,
        VALID_PASS_CRED,
        INVALID_USER_CRED,
        INVALID_PASS_CRED
    )
    print("\n--- Final Summary ---")
    print(test_results)

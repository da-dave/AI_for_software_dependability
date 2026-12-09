import requests

def test_login_functionality(login_url, username, password, expected_success_status_code=200, expected_alert_message="Logout successful"):
    """
    Tests a web application's login functionality.

    Args:
        login_url (str): The URL of the login page/endpoint.
        username (str): The username to use for login.
        password (str): The password to use for login.
        expected_success_status_code (int): The HTTP status code expected upon successful login.
        expected_alert_message (str): The expected message in an alert after a subsequent logout action.

    Returns:
        bool: True if the login and subsequent alert check pass, False otherwise.
    """
    print(f"Attempting to log in with user: {username}")
    try:
        # 1. Submit the login form
        login_payload = {
            'username': username,
            'password': password
        }
        response = requests.post(login_url, data=login_payload)

        # 2. Verify the login success status code
        if response.status_code != expected_success_status_code:
            print(f"FAIL: Login failed. Expected status code {expected_success_status_code}, but got {response.status_code}.")
            return False
        
        print("SUCCESS: Login request returned the expected status code.")

        # --- Simulation of subsequent logout and alert check ---
        # In a real scenario, you would navigate to a protected page, then trigger a logout.
        # For this test function, we simulate the final state check (e.g., checking a page that shows an alert).
        
        # Assume the successful login redirects to a page where a logout button exists.
        # We simulate hitting a 'logout' endpoint and checking the response content for the alert.
        logout_url = "http://example.com/logout" # Placeholder for the actual logout URL
        logout_response = requests.get(logout_url)
        
        if expected_alert_message in logout_response.text:
            print(f"SUCCESS: Logout simulation verified the expected alert message: '{expected_alert_message}'")
            return True
        else:
            print(f"FAIL: Logout simulation failed. Expected alert '{expected_alert_message}' not found in response.")
            return False

    except requests.exceptions.RequestException as e:
        print(f"ERROR: A network error occurred during the test: {e}")
        return False

if __name__ == '__main__':
    # Example usage (requires a running web service at these URLs)
    # success = test_login_functionality(
    #     login_url="http://localhost:8000/login",
    #     username="testuser",
    #     password="securepassword"
    # )
    # print(f"Overall Test Result: {success}")
    pass

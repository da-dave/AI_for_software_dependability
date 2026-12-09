import requests

def test_registration_form_with_invalid_data(url, username, password, email):
    """
    Tests a web application's registration form by submitting intentionally incorrect data.

    Args:
        url (str): The URL of the registration endpoint.
        username (str): The username to use (potentially invalid).
        password (str): The password to use (potentially invalid).
        email (str): The email to use (potentially already registered or invalid format).

    Returns:
        bool: True if an error message indicating a problem with the submission is found, False otherwise.
    """
    payload = {
        'username': username,
        'password': password,
        'email': email
    }

    try:
        response = requests.post(url, data=payload)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)

        # Check the response content for common error indicators
        content = response.text
        
        # Common error messages to look for (these might need adjustment based on the actual application)
        error_indicators = [
            "Invalid credentials",
            "Email already registered",
            "Password does not match",
            "Username already taken",
            "Please correct the input"
        ]

        for indicator in error_indicators:
            if indicator in content:
                print(f"Test successful: Found error indicator '{indicator}' in response.")
                return True
        
        print("Test failed: Submission was successful or no recognizable error message was found.")
        return False

    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the request: {e}")
        # If the request itself failed (e.g., connection error), we might consider this a test failure
        return False

if __name__ == '__main__':
    # Example usage (requires a running test server)
    # BASE_URL = "http://localhost:8000/register"
    # 
    # # Test case 1: Mismatched passwords (assuming the server handles this)
    # print("\n--- Testing Mismatched Passwords ---")
    # test_registration_form_with_invalid_data(
    #     BASE_URL, 
    #     "testuser", 
    #     "wrongpassword", 
    #     "test@example.com"
    # )
    # 
    # # Test case 2: Already registered email (assuming the server handles this)
    # print("\n--- Testing Already Registered Email ---")
    # test_registration_form_with_invalid_data(
    #     BASE_URL, 
    #     "anotheruser", 
    #     "somepassword", 
    #     "existing@example.com"
    # )
    pass

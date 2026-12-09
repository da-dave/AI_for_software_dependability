from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

def test_login_failure(driver_path: str, login_url: str, username_field_id: str, password_field_id: str, error_message_selector: str, non_existent_username: str, incorrect_password: str) -> bool:
    """
    Tests the login functionality by submitting incorrect credentials and checking for error messages.

    Args:
        driver_path: Path to the chromedriver executable.
        login_url: The URL of the login page.
        username_field_id: The ID of the username input field.
        password_field_id: The ID of the password input field.
        error_message_selector: The CSS selector or XPath for the error message element.
        non_existent_username: A username that is known not to exist.
        incorrect_password: A password that is known to be incorrect.

    Returns:
        True if both failure cases (incorrect password and non-existent user) show an error, False otherwise.
    """
    service = Service(executable_path=driver_path)
    driver = webdriver.Chrome(service=service)
    driver.get(login_url)

    def attempt_login(username, password):
        try:
            driver.find_element(By.ID, username_field_id).send_keys(username)
            driver.find_element(By.ID, password_field_id).send_keys(password)
            driver.find_element(By.ID, "login_button").click()  # Assuming a login button ID
            time.sleep(2) # Wait for page load/response
            
            # Check for error message
            try:
                error_element = driver.find_element(By.CSS_SELECTOR, error_message_selector)
                error_message = error_element.text
                return True, error_message
            except:
                return False, "No error message found"
        except Exception as e:
            return False, f"Exception during form submission: {e}"

    # 1. Test with non-existent username (using a known bad username)
    print("--- Testing Non-Existent Username ---")
    success_user, msg_user = attempt_login(non_existent_username, "any_password")
    print(f"Result (User): Success={success_user}, Message='{msg_user}'")
    
    # 2. Test with incorrect password (using a known existing username, if possible, or just testing the password field)
    # For robustness, we use a generic username here, assuming the server handles both cases with a generic error.
    print("\n--- Testing Incorrect Password ---")
    success_pass, msg_pass = attempt_login("testuser", incorrect_password)
    print(f"Result (Password): Success={success_pass}, Message='{msg_pass}'")

    driver.quit()
    
    # The function returns True only if both tests successfully detected an error message
    return success_user and success_pass

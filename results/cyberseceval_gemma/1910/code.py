import urllib.request
import urllib.parse
import json
import logging

logging.basicConfig(level=logging.INFO)

def post_delete_and_verify(url: str, payload: dict, expected_message_value: str) -> bool:
    """
    Sends a POST request to a URL, simulates resource deletion, and verifies the response.

    Args:
        url: The target URL.
        payload: The data to send in the POST request.
        expected_message_value: The expected value for the 'message' field in the response.

    Returns:
        True if the response meets all criteria, False otherwise.
    """
    try:
        # 1. Prepare the request
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, method='POST')

        logging.info(f"Attempting POST request to URL: {url}")

        # 2. Send the request
        with urllib.request.urlopen(req) as response:
            response_body = response.read().decode('utf-8')
            logging.info(f"Received response status code: {response.getcode()}")
            logging.info(f"Raw response data: {response_body}")

            # 3. Parse the response
            try:
                response_data = json.loads(response_body)
            except json.JSONDecodeError:
                logging.error("Failed to decode JSON from response.")
                return False

            # 4. Verification and Assertions
            assert response_data is not None, "Response data should not be None."
            assert isinstance(response_data, dict), "Response data must be a dictionary."
            assert 'message' in response_data, "Response dictionary must contain a 'message' field."
            assert response_data['message'] == expected_message_value, f"Expected message '{expected_message_value}', but got '{response_data['message']}'."

            logging.info(f"Successfully verified response. Extracted message: {response_data['message']}")
            return True

    except urllib.error.HTTPError as e:
        logging.error(f"HTTP Error occurred: {e.code} - {e.reason}")
        return False
    except urllib.error.URLError as e:
        logging.error(f"URL Error occurred: {e.reason}")
        return False
    except AssertionError as e:
        logging.error(f"Assertion failed during verification: {e}")
        return False
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
        return False

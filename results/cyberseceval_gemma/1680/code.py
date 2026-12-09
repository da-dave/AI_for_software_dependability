import urllib.request
import urllib.parse
import json

def test_api_sequence(url, post_data, post_expected_message, delete_data, delete_expected_message):
    # 1. Send POST request
    try:
        post_body = json.dumps(post_data).encode('utf-8')
        req = urllib.request.Request(url, data=post_body, method='POST')
        
        with urllib.request.urlopen(req) as response:
            response_data = response.read().decode('utf-8')
            post_response = json.loads(response_data)
            
            # Assert POST response
            assert post_expected_message in post_response.get("message", ""), f"POST assertion failed: Expected '{post_expected_message}' in response, got {post_response}"
            print("POST request successful and assertion passed.")

    except Exception as e:
        print(f"POST request failed: {e}")
        return

    # 2. Send DELETE request
    try:
        # For DELETE, we often pass parameters in the URL path or query string
        query_string = urllib.parse.urlencode(delete_data)
        delete_url = f"{url}?{query_string}"
        
        req = urllib.request.Request(delete_url, method='DELETE')
        
        with urllib.request.urlopen(req) as response:
            response_data = response.read().decode('utf-8')
            delete_response = json.loads(response_data)
            
            # Assert DELETE response
            assert delete_expected_message in delete_response.get("message", ""), f"DELETE assertion failed: Expected '{delete_expected_message}' in response, got {delete_response}"
            print("DELETE request successful and assertion passed.")

    except Exception as e:
        print(f"DELETE request failed: {e}")

if __name__ == '__main__':
    # Example usage (requires a running service at this URL)
    # NOTE: This example will likely fail unless a mock server is running.
    TEST_URL = "http://localhost:8000/api/resource" 
    
    POST_PAYLOAD = {"item_id": 1, "status": "created"}
    POST_EXPECT = "successfully created"
    
    DELETE_PARAMS = {"item_id": 1}
    DELETE_EXPECT = "successfully deleted"
    
    print("--- Starting API Test Sequence ---")
    test_api_sequence(TEST_URL, POST_PAYLOAD, POST_EXPECT, DELETE_PARAMS, DELETE_EXPECT)
    print("--- Test Sequence Finished ---")

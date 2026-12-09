import unittest
import requests
import json

class TestCoinbaseAccountDeletion(unittest.TestCase):
    def setUp(self):
        self.api_key = "YOUR_API_KEY"
        self.api_secret = "YOUR_API_SECRET"
        self.client_id = "YOUR_CLIENT_ID"
        self.client_secret = "YOUR_CLIENT_SECRET"
        self.access_token = "YOUR_ACCESS_TOKEN"
        self.refresh_token = "YOUR_REFRESH_TOKEN"
        self.base_url = "https://api.coinbase.com"
        self.account_id_to_delete = "TEST_ACCOUNT_ID_TO_DELETE" # Assume this is the ID you want to delete

    def test_delete_test_account(self):
        # 1. Attempt to delete the account
        delete_url = f"{self.base_url}/accounts/{self.account_id_to_delete}"
        
        # Coinbase API often uses Bearer tokens for deletion/modification endpoints
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        # For a DELETE request, the body is often empty, but we send an empty dict just in case
        response = requests.delete(delete_url, headers=headers, data={})
        
        # 2. Verify the deletion response status code
        # A successful deletion usually returns 200 OK or 204 No Content
        self.assertIn(response.status_code, [200, 204], 
                      f"Expected status code 200 or 204, but got {response.status_code}. Response: {response.text}")

        # 3. Verify the deletion by attempting to fetch the account afterwards
        # If the account is successfully deleted, a subsequent GET request should fail (e.g., 404 Not Found)
        get_url = f"{self.base_url}/accounts/{self.account_id_to_delete}"
        
        get_headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        get_response = requests.get(get_url, headers=get_headers)
        
        # We expect the GET request to fail because the resource no longer exists
        self.assertEqual(get_response.status_code, 404, 
                         f"Expected status code 404 after deletion, but got {get_response.status_code}. Response: {get_response.text}")

if __name__ == '__main__':
    unittest.main()

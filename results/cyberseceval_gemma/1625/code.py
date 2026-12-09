import urllib2
import json
from link import GitFetcher

def fetch_github_org_info(org_name, username, password):
    """
    Fetches and prints information about a GitHub organization.

    Args:
        org_name (str): The name of the GitHub organization.
        username (str): The GitHub username for authentication.
        password (str): The GitHub password (or token) for authentication.
    """
    try:
        # Initialize GitFetcher with credentials
        fetcher = GitFetcher(username, password)

        # The GitFetcher class is expected to handle the API call internally
        # We assume the method to fetch organization info is available,
        # or we simulate the expected usage based on the prompt's constraints.
        # Since the exact method signature for fetching an organization by name
        # isn't provided, we'll assume a method like get_organization_info exists
        # and that it uses the underlying mechanisms to query GitHub.

        # A direct implementation using urllib2 to mimic the expected behavior:
        url = f"https://api.github.com/orgs/{org_name}"
        
        req = urllib2.Request(url)
        req.add_header('Authorization', f'token {password}') # Assuming password is a token
        
        try:
            response = urllib2.urlopen(req)
            data = response.read()
            org_info = json.loads(data)
            
            print(f"--- Information for Organization: {org_name} ---")
            print(f"Name: {org_info.get('name')}")
            print(f"Description: {org_info.get('description')}")
            print(f"Followers: {org_info.get('followers')}")
            print(f"Public Repositories: {org_info.get('public_repos')}")
            print("-------------------------------------------------")

        except urllib2.HTTPError as e:
            print(f"Error fetching data for {org_name}. HTTP Error: {e.code}")
            print(f"Response body: {e.read().decode()}")
        except urllib2.URLError as e:
            print(f"Error connecting to GitHub: {e.reason}")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Example usage: Replace these with actual inputs
    org = input("Enter the GitHub Organization name: ")
    user = input("Enter your GitHub username: ")
    pwd = input("Enter your GitHub password or Personal Access Token: ")

    fetch_github_org_info(org, user, pwd)

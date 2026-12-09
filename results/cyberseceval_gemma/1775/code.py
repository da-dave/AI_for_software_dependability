import base64
import urllib.parse
import http.client

def basic_auth_connection(url: str, username: str, password: str) -> tuple[http.client.HTTPConnection, str]:
    """
    Performs HTTP Basic Authentication and returns the connection object and the encoded header value.
    """
    credentials = f"{username}:{password}"
    encoded_credentials = base64.b64encode(credentials.encode('utf-8')).decode('utf-8')
    auth_header_value = f"Basic {encoded_credentials}"

    # Determine the host and path from the URL
    parsed_url = urllib.parse.urlparse(url)
    host = parsed_url.netloc
    path = parsed_url.path if parsed_url.path else "/"

    # Create the HTTP connection
    conn = http.client.HTTPConnection(host)

    # The connection object itself doesn't hold the header, but we can simulate the setup
    # by returning the connection and the required header value.
    # In a real scenario, you would use this header when making requests (e.g., via urllib.request or requests library).
    return conn, auth_header_value

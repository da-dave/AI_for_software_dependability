import requests
import urllib.parse

def initiate_oauth2_flow(client_id: str, client_secret: str, authorization_base_url: str, redirect_uri: str, scope: str = "openid profile email") -> str:
    """
    Performs the initial step of OAuth2 authentication by generating the authorization URL.

    Args:
        client_id: The client's public identifier.
        client_secret: The client's secret key.
        authorization_base_url: The base URL for the authorization endpoint (e.g., 'https://api.example.com/oauth/authorize').
        redirect_uri: The URL where the user will be redirected after authorization.
        scope: A space-separated string of requested scopes.

    Returns:
        The complete, redirectable authorization URL.
    """
    params = {
        "client_id": client_id,
        "response_type": "code",
        "scope": scope,
        "redirect_uri": redirect_uri,
        # state is often recommended for CSRF protection, but omitted here for simplicity
    }

    query_string = urllib.parse.urlencode(params)
    authorization_url = f"{authorization_base_url}?{query_string}"
    return authorization_url

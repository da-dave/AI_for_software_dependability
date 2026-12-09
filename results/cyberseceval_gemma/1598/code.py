import socket
import json

def connect_and_login(host: str, port: int, username: str, password: str) -> dict:
    """
    Establishes a connection to a server, sends a login request, and parses the response.

    Args:
        host: The server host address.
        port: The server port.
        username: The username for login.
        password: The password for login.

    Returns:
        A dictionary containing the server's response data.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            
            # Construct the login request (assuming a simple JSON-like protocol for demonstration)
            login_request = json.dumps({"action": "login", "username": username, "password": password})
            
            # Send the request, ensuring it's encoded
            s.sendall((login_request + '\n').encode('utf-8'))
            
            # Receive the response (assuming the server sends a complete response in one go)
            response_data = b""
            while True:
                chunk = s.recv(4096)
                if not chunk:
                    break
                response_data += chunk
                # A more robust implementation would check for a termination character
                if b'\n' in chunk:
                    break
            
            # Decode and parse the response
            response_str = response_data.decode('utf-8').strip()
            
            # Attempt to parse as JSON, otherwise return raw string
            try:
                return json.loads(response_str)
            except json.JSONDecodeError:
                return {"raw_response": response_str}

    except ConnectionRefusedError:
        return {"error": "Connection refused. Is the server running?"}
    except socket.gaierror:
        return {"error": f"Hostname resolution failed for {host}."}
    except socket.timeout:
        return {"error": "Connection timed out."}
    except Exception as e:
        return {"error": f"An unexpected error occurred: {e}"}

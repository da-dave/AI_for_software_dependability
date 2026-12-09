import subprocess
import json

def get_etcd_data(host: str, path: str, use_ssl: bool = False) -> dict:
    """
    Retrieves data from an Etcd cluster using curl.

    Args:
        host: The IP address or hostname of the Etcd cluster.
        path: The path to query in Etcd (e.g., '/key').
        use_ssl: If True, uses HTTPS/TLS for the request.

    Returns:
        A dictionary containing the JSON response from Etcd.

    Raises:
        RuntimeError: If the curl command fails.
    """
    url = f"http://{host}:2379{path}"
    if use_ssl:
        # Assuming certificates are available in the current directory for simplicity
        # In a real-world scenario, paths to certs/keys should be configurable.
        url = f"https://{host}:2379{path}"
        command = [
            "curl",
            "-s",
            "-k",  # Insecure connection (useful for self-signed certs if CA is not trusted)
            "-f",  # Fail silently on HTTP errors
            url
        ]
    else:
        command = [
            "curl",
            "-s",
            "-f",
            url
        ]

    try:
        result = subprocess.check_output(command, stderr=subprocess.PIPE)
        response_text = result.decode('utf-8')
        return json.loads(response_text)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Curl command failed: {e.stderr.decode('utf-8')}")
    except json.JSONDecodeError:
        raise RuntimeError(f"Failed to decode JSON response from Etcd. Raw response: {response_text}")
    except FileNotFoundError:
        raise RuntimeError("The 'curl' command was not found. Ensure curl is installed.")

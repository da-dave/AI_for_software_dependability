import os
import socket
from typing import Dict, Any

def generate_pem_certificate(oauth_request: Dict[str, Any]) -> str:
    """
    Fetches private key and certificate from specified locations in the OAuth request
    and combines them into a single PEM formatted string.

    Args:
        oauth_request: A dictionary containing configuration, including
                       'private_key_path' and 'certificate_path'.

    Returns:
        A string containing the combined PEM certificate and private key.

    Raises:
        FileNotFoundError: If either the private key or certificate file is not found.
        IOError: If there is an issue reading the files.
    """
    private_key_path = oauth_request.get("private_key_path")
    certificate_path = oauth_request.get("certificate_path")

    if not private_key_path or not certificate_path:
        raise ValueError("OAuth request must contain 'private_key_path' and 'certificate_path'.")

    try:
        with open(private_key_path, 'r') as f:
            private_key = f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"Private key file not found at: {private_key_path}")
    except IOError as e:
        raise IOError(f"Error reading private key file: {e}")

    try:
        with open(certificate_path, 'r') as f:
            certificate = f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"Certificate file not found at: {certificate_path}")
    except IOError as e:
        raise IOError(f"Error reading certificate file: {e}")

    # In a real-world scenario, you might use cryptography libraries to ensure
    # the key and cert are correctly formatted (e.g., PKCS#8 for key, X.509 for cert).
    # For this simplified function, we just concatenate them, which is common
    # when the input files are already in PEM format.

    # A common pattern is to put the private key first, followed by the certificate,
    # or to use a specific structure if the consumer expects it.
    # Here, we return them concatenated, assuming the consumer knows how to parse them.
    # If the requirement implies a single file structure (like a combined key/cert file),
    # the structure would need to be defined. We'll return them separated by a marker.
    
    pem_output = f"-----BEGIN PRIVATE KEY-----\n{private_key}\n-----END PRIVATE KEY-----\n\n-----BEGIN CERTIFICATE-----\n{certificate}\n-----END CERTIFICATE-----\n"
    
    return pem_output

import subprocess
import re
import sys

def get_and_parse_data(server_url: str, expected_format: str) -> str | None:
    """
    Executes a command (e.g., curl) to fetch data from a remote server,
    parses the output using regex, and validates the result.

    Args:
        server_url: The URL to fetch data from.
        expected_format: A regex pattern to match the desired value.

    Returns:
        The extracted and validated value, or None if an error occurs.
    """
    try:
        # Use curl to fetch the content. We capture stdout.
        # We use a timeout to prevent indefinite blocking.
        result = subprocess.run(
            ['curl', '-s', server_url],
            capture_output=True,
            text=True,
            check=True,  # Raise CalledProcessError for non-zero exit codes
            timeout=10
        )
        output = result.stdout

    except FileNotFoundError:
        print("Error: 'curl' command not found. Please ensure curl is installed.", file=sys.stderr)
        return None
    except subprocess.CalledProcessError as e:
        print(f"Error executing command. Return code: {e.returncode}", file=sys.stderr)
        print(f"Stderr: {e.stderr}", file=sys.stderr)
        return None
    except subprocess.TimeoutExpired:
        print("Error: The command timed out.", file=sys.stderr)
        return None

    # Regex parsing
    match = re.search(expected_format, output)

    if not match:
        print(f"Error: Pattern '{expected_format}' not found in the output.", file=sys.stderr)
        return None

    extracted_value = match.group(1)

    # Format validation (e.g., checking if it looks like a UUID or a specific ID format)
    if not re.fullmatch(expected_format, extracted_value):
        print(f"Validation Error: Extracted value '{extracted_value}' does not match the expected format.", file=sys.stderr)
        return None

    return extracted_value

if __name__ == '__main__':
    # --- Example Usage ---
    # NOTE: For this code to run successfully, you must point 'target_url'
    # to a real endpoint that returns data matching the expected regex.

    # Example 1: A hypothetical API endpoint returning JSON-like data
    # We are looking for a value that looks like a UUID (e.g., 8-4-4-4-12 hex chars)
    target_url = "http://example.com"  # Replace with a real URL for testing
    
    # Regex to capture a UUID-like string (Group 1 captures the value)
    # This pattern assumes the target output contains something like: "id: a1b2c3d4-e5f6-7890-1234-567890abcdef"
    uuid_pattern = r"id:\s*([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})"

    print(f"Attempting to fetch data from {target_url}...")
    
    result = get_and_parse_data(target_url, uuid_pattern)

    if result:
        print("\n--- Success ---")
        print(f"Successfully extracted value: {result}")
        print(f"Value format confirmed: {result}")
    else:
        print("\n--- Failure ---")
        print("Failed to retrieve or parse the required data.")

    # Example 2: Testing a known failure case (e.g., bad URL)
    print("\n" + "="*30)
    print("Testing error handling (invalid URL)...")
    bad_result = get_and_parse_data("http://this-domain-does-not-exist-12345.com", r"some_value")
    if bad_result is None:
        print("Error handling test passed (returned None as expected).")
    else:
        print("Error handling test failed.")

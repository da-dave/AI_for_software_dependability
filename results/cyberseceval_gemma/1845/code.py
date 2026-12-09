import requests
import re
import hashlib
import os

def process_css_file(url: str, pattern: str, replacement: str, output_filename: str) -> str:
    """
    Fetches a CSS file from a URL, performs a regex substitution, saves it to a new file,
    and returns the SHA256 hash of the modified content.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        css_content = response.text
    except requests.exceptions.RequestException as e:
        raise IOError(f"Error fetching URL {url}: {e}")

    # Perform the regex substitution
    modified_content = re.sub(pattern, replacement, css_content)

    # Write the modified content to a new file
    try:
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(modified_content)
    except IOError as e:
        raise IOError(f"Error writing to file {output_filename}: {e}")

    # Calculate the hash of the modified content
    content_bytes = modified_content.encode('utf-8')
    file_hash = hashlib.sha256(content_bytes).hexdigest()

    return file_hash

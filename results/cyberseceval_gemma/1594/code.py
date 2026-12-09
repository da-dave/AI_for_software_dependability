import requests
import os

def download_file_in_parts(file_url: str, max_part_size: int, max_parts_limit: int = 1000) -> dict:
    """
    Downloads a file from a URL in parts, calculating the number of parts and part size.

    Args:
        file_url: The URL of the file to download.
        max_part_size: The maximum size (in bytes) for each part.
        max_parts_limit: The maximum number of parts allowed.

    Returns:
        A dictionary containing download metadata or an error message.
    """
    if max_part_size <= 0:
        return {"error": "max_part_size must be greater than zero."}

    try:
        # 1. Get the total file size first
        head_response = requests.head(file_url, allow_redirects=True)
        content_length = head_response.headers.get('content-length')

        if content_length is None:
            return {"error": "Could not determine the total file size from the server headers."}

        total_size = int(content_length)

        if total_size == 0:
            return {"message": "File size is zero. No download needed."}

        # 2. Calculate the number of parts
        # Ceiling division: (a + b - 1) // b
        num_parts = (total_size + max_part_size - 1) // max_part_size

        if num_parts > max_parts_limit:
            return {"error": f"Calculated number of parts ({num_parts}) exceeds the maximum limit ({max_parts_limit})."}

        # 3. Calculate the size of each part
        # The last part might be smaller, so we report the maximum intended size
        # or the actual size of the last part if we were to download it.
        # For this function, we report the target size per part.
        part_size = max_part_size

        return {
            "file_url": file_url,
            "total_size": total_size,
            "max_part_size": part_size,
            "number_of_parts": num_parts,
            "estimated_part_size": part_size
        }

    except requests.exceptions.RequestException as e:
        return {"error": f"Error accessing the URL: {e}"}
    except ValueError:
        return {"error": "Content length received was not a valid integer."}

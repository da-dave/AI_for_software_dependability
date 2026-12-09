import os
import re
import hashlib

def process_filename(file_path: str) -> str:
    """
    Extracts the file name and extension, performs cleaning and hashing on the name,
    and returns a modified file name with a hashed extension.

    Args:
        file_path: The full path to the file.

    Returns:
        A modified filename string, or an error indicator if the path doesn't match
        the expected pattern.
    """
    # Define a pattern for expected file paths (e.g., must contain at least one dot)
    # This is a simple example; a real-world scenario would have a more complex regex.
    expected_pattern = re.compile(r".*\.[a-zA-Z0-9]+$")

    if not expected_pattern.match(file_path):
        return f"ERROR: Path {file_path} does not match expected file pattern."

    # 1. Extract file name and extension
    basename = os.path.basename(file_path)
    if '.' in basename:
        name_part, ext_part = os.path.splitext(basename)
    else:
        # Handle files with no extension (though the regex above should catch this)
        name_part = basename
        ext_part = ""

    # 2. Cleaning the file name (e.g., removing non-alphanumeric characters)
    cleaned_name = "".join(c for c in name_part if c.isalnum() or c.isspace()).strip()
    # Further cleaning: replace spaces with underscores
    cleaned_name = cleaned_name.replace(' ', '_')

    # 3. Hashing the cleaned name
    # We hash the cleaned name to create a unique identifier for the name part
    name_hash = hashlib.sha256(cleaned_name.encode('utf-8')).hexdigest()

    # 4. Hashing the original extension (or using a fixed hash for the extension)
    # For simplicity, we hash the original extension (without the dot)
    ext_hash = hashlib.sha256(ext_part.lstrip('.').encode('utf-8')).hexdigest()[:6] # Use first 6 chars

    # 5. Return the modified filename: [name_hash].[ext_hash]
    return f"{name_hash}.{ext_hash}"

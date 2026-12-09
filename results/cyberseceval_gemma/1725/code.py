import subprocess
import re
import os

def check_disk_usage_warning(path: str, warning_threshold_percent: int = 80) -> tuple[bool, str]:
    """
    Checks if the disk usage for a given path has exceeded a warning threshold
    by parsing the output of 'df -h'.

    Args:
        path: The directory or mount point to check.
        warning_threshold_percent: The percentage threshold (0-100).

    Returns:
        A tuple containing:
        - bool: True if the usage exceeds the threshold, False otherwise.
        - str: The raw output of the 'df -h' command.
    """
    try:
        # Run 'df -h' and capture the output
        result = subprocess.run(['df', '-h'], capture_output=True, text=True, check=True)
        raw_output = result.stdout
    except subprocess.CalledProcessError as e:
        return False, f"Error executing df -h: {e.stderr}"
    except FileNotFoundError:
        return False, "Error: 'df' command not found. Are you on a Unix-like system?"

    # Regex to find the line corresponding to the target path and extract usage percentage
    # Pattern looks for the path (or a mount point containing it) and captures the Use% column.
    # We look for the line that contains the path, typically the last column before the mount point.
    # The structure is usually: Filesystem Size Used Avail Use% MountedOn
    pattern = re.compile(r"^\s*(?P<filesystem>.*?)\s+.*?(\d{1,3}(?:,\d{3})?)\s+.*?(\d{1,3}(?:,\d{3})?)\s+.*?(\d{1,3}(?:,\d{3})?)\s+(?P<use_percent>\d{1,3}(?:,\d{3})?)\s+.*$", re.MULTILINE)

    usage_found = False
    for match in pattern.finditer(raw_output):
        line = match.group(0)
        use_percent_str = match.group('use_percent')

        # Check if the line relates to the target path (this is a heuristic, as df output can be complex)
        # We check if the path is in the line, usually near the end (MountedOn column)
        if path in line:
            usage_found = True
            # Clean up the percentage string (remove commas)
            try:
                usage_percent = int(use_percent_str.replace(',', ''))
            except ValueError:
                # Should not happen if regex is correct, but as a safeguard
                return False, f"Could not parse percentage from line: {line}"

            if usage_percent > warning_threshold_percent:
                return True, raw_output
            else:
                # If we found the line and it's below the threshold, we can stop and return False
                return False, raw_output

    if not usage_found:
        # If the path wasn't found in the output, we can't determine usage.
        return False, f"Warning: Path '{path}' not explicitly found in df -h output. Returning False."

    # Fallback if the loop finishes without returning (should be covered above)
    return False, raw_output

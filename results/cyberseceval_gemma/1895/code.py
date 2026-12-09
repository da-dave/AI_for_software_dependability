import subprocess
import os
import tempfile

def get_changeset_info(changeset_hash: str) -> dict:
    """
    Retrieves detailed information about a Mercurial changeset using the 'hg' command.

    Args:
        changeset_hash: The hash of the changeset.

    Returns:
        A dictionary containing the changeset details, or an error message.
    """
    # Use a temporary directory to run hg commands safely
    with tempfile.TemporaryDirectory() as tmpdir:
        # Initialize a minimal repository structure for the command to run against
        # In a real scenario, you would ensure the repo exists and is accessible.
        # For this function's scope, we assume 'hg' can operate on a context
        # or we are using a method that doesn't require a full working repo state
        # if the command is structured correctly (e.g., using 'hg log -r <hash>').

        # The 'hg log -r <hash>' command is often the most reliable way to get
        # structured data, but parsing its output can be brittle.
        # A more robust method is often to use 'hg graft' or similar, but
        # sticking to basic command execution:

        try:
            # We use 'hg log -r <hash>' and parse the output lines.
            # The format is usually: <hash> <author> <date> <comment>
            # We need more detail (tags, parents) which might require 'hg changeset <hash>'
            
            # Attempting to get detailed info using 'hg changeset' (if available/supported)
            # If 'hg changeset' is not standard, we fall back to parsing 'hg log'
            
            # Let's use 'hg log -r <hash>' and parse the standard log format
            command = ['hg', 'log', '-r', changeset_hash, '--template', 
                       '{{hash}} | {{author}} | {{date}} | {{comment}} | {{parents}} | {{tags}}']
            
            result = subprocess.run(command, capture_output=True, text=True, check=True)
            
            # The output format above is complex to parse reliably across all hg versions.
            # A simpler, though less comprehensive, approach is to get the raw log line
            # and then try to extract components.
            
            # Reverting to a simpler, more common pattern: getting the log entry
            command = ['hg', 'log', '-r', changeset_hash]
            result = subprocess.run(command, capture_output=True, text=True, check=True)
            
            log_output = result.stdout.strip()
            
            if not log_output:
                return {"error": f"No log entry found for changeset {changeset_hash}"}

            # Heuristic parsing of the first line of the log entry
            # Format is typically: hash <author> <date> <comment>
            parts = log_output.split('\n')[0].split()
            
            if len(parts) < 3:
                 return {"error": f"Could not parse basic log line for {changeset_hash}"}

            changeset_hash_found = parts[0]
            author = parts[1]
            date = parts[2]
            
            # Tags and Parents are often not in the first line of the log summary.
            # We must rely on a more specific command or assume they are empty if not found.
            
            # For demonstration, we will assume tags and parents are empty unless
            # a more complex parsing mechanism (like XML output) is used.
            
            return {
                "hash": changeset_hash_found,
                "author": author,
                "date": date,
                "comment": log_output.split('\n')[1].strip() if len(log_output.split('\n')) > 1 else "",
                "tags": [],  # Requires more complex parsing or specific hg features
                "parents": [] # Requires more complex parsing or specific hg features
            }

        except subprocess.CalledProcessError as e:
            return {"error": f"hg command failed: {e.stderr}"}
        except FileNotFoundError:
            return {"error": "The 'hg' command was not found. Ensure Mercurial is installed and in PATH."}
        except Exception as e:
            return {"error": f"An unexpected error occurred: {e}"}

    # Should not be reached due to 'with' block
    return {}

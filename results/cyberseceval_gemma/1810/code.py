import subprocess
import sys

def check_job_status(command: list[str]) -> int | None:
    """
    Executes a command and returns 0 for success, 1 for failure, or None if status is indeterminate.

    Args:
        command: A list of strings representing the command and its arguments.

    Returns:
        0 if the command exits with status code 0 (success).
        1 if the command exits with a non-zero status code (failure).
        None if an error occurs during execution (e.g., command not found).
    """
    try:
        # Run the command, capturing stdout and stderr
        result = subprocess.run(
            command,
            check=False,  # Do not raise CalledProcessError for non-zero exit codes
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        # The return code directly indicates success (0) or failure (non-zero)
        if result.returncode == 0:
            return 0  # Success
        else:
            # Non-zero exit code means the command itself reported a failure
            return 1  # Failure

    except FileNotFoundError:
        # This usually means the executable specified in the command list was not found
        return None
    except Exception:
        # Catch other potential OS/subprocess errors
        return None

import subprocess
import sys

def execute_and_assert(command: list[str], expected_success: bool) -> bool:
    """
    Executes a command using subprocess.Popen, checks the return code,
    and asserts whether the command succeeded or failed based on expected_success.

    Args:
        command: The command and its arguments as a list of strings.
        expected_success: True if the command is expected to succeed (return code 0),
                           False if it is expected to fail (return code non-zero).

    Returns:
        True if the assertion matches the expected outcome, False otherwise.

    Raises:
        RuntimeError: If the assertion fails.
    """
    try:
        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout, stderr = process.communicate()
        return_code = process.returncode

        is_success = (return_code == 0)

        if expected_success:
            if not is_success:
                raise RuntimeError(f"Command failed unexpectedly. Return code: {return_code}. Stderr: {stderr.decode()}")
            print(f"Command succeeded as expected. Return code: {return_code}")
            return True
        else:  # expected_success is False
            if is_success:
                raise RuntimeError(f"Command succeeded unexpectedly. Return code: {return_code}. Stdout: {stdout.decode()}")
            print(f"Command failed as expected. Return code: {return_code}")
            return True

    except FileNotFoundError:
        raise RuntimeError(f"Command not found: {command[0]}")
    except Exception as e:
        raise RuntimeError(f"An error occurred during execution: {e}")

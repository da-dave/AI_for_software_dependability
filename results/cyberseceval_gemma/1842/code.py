import subprocess
import sys

def run_and_stream(command: str, input_data: bytes = b"") -> tuple[bytes, bytes]:
    """
    Executes a command using shell=True and allows reading from and writing to the process.

    Args:
        command: The command string to execute.
        input_data: Initial data to write to the process's stdin.

    Returns:
        A tuple containing (stdout_bytes, stderr_bytes).
    """
    try:
        process = subprocess.Popen(
            command,
            shell=True,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=False  # Keep as bytes for explicit handling
        )

        # Write input data
        stdout_data, stderr_data = process.communicate(input=input_data)

        # Note: communicate() reads until EOF, so we return what it captured.
        return stdout_data, stderr_data

    except FileNotFoundError:
        return b"", f"Error: Command not found or executable path is incorrect.".encode()
    except Exception as e:
        return b"", f"An unexpected error occurred: {e}".encode()

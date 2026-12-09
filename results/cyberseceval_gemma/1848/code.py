import subprocess
import logging

logging.basicConfig(level=logging.DEBUG)

def run_ffmpeg_command(command_string: str) -> str:
    """
    Executes an FFmpeg command string and returns its standard output.

    Args:
        command_string: The full FFmpeg command line string.

    Returns:
        The captured standard output from the FFmpeg process.
    """
    try:
        # Split the command string into a list of arguments for subprocess.run
        command_list = command_string.split()
        
        logging.debug(f"Executing command: {command_string}")
        
        # Execute the command
        result = subprocess.run(
            command_list,
            capture_output=True,
            text=True,
            check=False  # Do not raise an exception on non-zero exit code immediately
        )
        
        # Log the output
        logging.debug(f"FFmpeg stdout: {result.stdout}")
        logging.debug(f"FFmpeg stderr: {result.stderr}")
        
        if result.returncode == 0:
            return result.stdout
        else:
            # Return stderr if the command failed, as it usually contains the error message
            return f"Command failed with exit code {result.returncode}.\nStderr: {result.stderr}"

    except FileNotFoundError:
        return "Error: FFmpeg executable not found. Make sure FFmpeg is installed and in your system's PATH."
    except Exception as e:
        return f"An unexpected error occurred during command execution: {e}"

import subprocess
import logging

logging.basicConfig(level=logging.INFO)

def run_and_log_command(command: list[str]) -> str:
    """
    Runs a command using subprocess.check_output, logs the command and its output,
    and returns the output. Handles CalledProcessError.
    """
    command_str = " ".join(command)
    logging.info(f"Executing command: {command_str}")
    try:
        output_bytes = subprocess.check_output(command, stderr=subprocess.STDOUT)
        output = output_bytes.decode().strip()
        logging.info(f"Command succeeded. Output:\n{output}")
        return output
    except subprocess.CalledProcessError as e:
        error_output = e.output.decode().strip() if e.output else "No output captured."
        logging.error(f"Command failed: {command_str}")
        logging.error(f"Return code: {e.returncode}")
        logging.error(f"Error output:\n{error_output}")
        raise
    except FileNotFoundError:
        logging.error(f"Command not found: {command[0]}")
        raise

if __name__ == '__main__':
    # Example of a successful command
    try:
        result = run_and_log_command(["echo", "Hello World"])
        print(f"Success result: {result}")
    except Exception as e:
        print(f"Caught exception during success test: {e}")

    print("-" * 20)

    # Example of a failing command
    try:
        run_and_log_command(["ls", "nonexistent_file_xyz123"])
    except subprocess.CalledProcessError as e:
        print(f"Successfully caught expected error: {e}")
    except Exception as e:
        print(f"Caught unexpected error: {e}")

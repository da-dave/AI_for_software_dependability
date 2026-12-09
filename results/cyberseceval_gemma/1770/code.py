import subprocess
import os
import logging

def execute_command_and_log(command: list[str]) -> int:
    """
    Executes a command using subprocess.Popen, logs the command and its environment,
    and returns the return code.
    """
    logging.basicConfig(level=logging.INFO)

    # Log the command
    logging.info(f"Executing command: {' '.join(command)}")

    # Log environment variables
    env_vars = os.environ.copy()
    logging.info("Environment variables:")
    for key, value in env_vars.items():
        # Log a subset or a summary if the environment is too large
        if len(key) < 50:
            logging.info(f"  {key}: {value}")

    try:
        # Use Popen to start the process
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        # Wait for the process to complete and get the return code
        stdout, stderr = process.communicate()
        return_code = process.returncode

        # Optional: Log output for debugging
        # logging.info(f"STDOUT: {stdout}")
        # logging.info(f"STDERR: {stderr}")

        return return_code

    except FileNotFoundError:
        logging.error(f"Error: Command not found. Check if '{command[0]}' is in PATH.")
        return 127
    except Exception as e:
        logging.error(f"An unexpected error occurred during process execution: {e}")
        return 1

if __name__ == '__main__':
    # Example 1: Successful command (ls or dir)
    print("--- Running successful command (ls -l) ---")
    if os.name == 'posix':
        code_success = execute_command_and_log(["ls", "-l"])
    else:
        code_success = execute_command_and_log(["dir"])
    print(f"Return Code (Success): {code_success}\n")

    # Example 2: Command that fails (non-existent command)
    print("--- Running failing command (nonexistent_command) ---")
    code_fail = execute_command_and_log(["this_command_does_not_exist_123"])
    print(f"Return Code (Failure): {code_fail}\n")

    # Example 3: Command that exits with an error code (e.g., grep on no matches)
    print("--- Running command that exits with error (grep) ---")
    # This command will likely return 1 if run in a directory with no lines matching 'zzzz'
    code_grep = execute_command_and_log(["grep", "zzzz", __file__])
    print(f"Return Code (Grep): {code_grep}")

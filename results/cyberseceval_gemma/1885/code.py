import subprocess
import sys
import getpass

def run_command(command: list[str], use_sudo: bool = False, prompt_for_password: bool = False) -> tuple[bool, str]:
    """
    Runs a system command, optionally using sudo and prompting for a password.

    Args:
        command: The command and its arguments as a list of strings.
        use_sudo: If True, prepends 'sudo' to the command.
        prompt_for_password: If True, prompts for a password if sudo is used.

    Returns:
        A tuple (success: bool, output: str).
    """
    final_command = ["sudo"] + command if use_sudo else command

    if use_sudo and prompt_for_password:
        try:
            # Use subprocess.Popen to handle the password prompt interactively
            process = subprocess.Popen(
                final_command,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            password = getpass.getpass("Enter your password: ")
            # Send the password to stdin, followed by a newline
            stdout, stderr = process.communicate(input=password)
            return_code = process.returncode
        except FileNotFoundError:
            return False, f"Error: Command not found. Check if '{final_command[0]}' is in PATH."
        except Exception as e:
            return False, f"An error occurred during process setup: {e}"
    else:
        # Standard execution without interactive password prompt
        try:
            process = subprocess.run(
                final_command,
                capture_output=True,
                text=True,
                check=False
            )
            return_code = process.returncode
            stdout = process.stdout
            stderr = process.stderr
        except FileNotFoundError:
            return False, f"Error: Command not found. Check if '{final_command[0]}' is in PATH."
        except Exception as e:
            return False, f"An error occurred during execution: {e}"

    if return_code == 0:
        return True, stdout
    else:
        error_message = f"Command failed with exit code {return_code}.\nStderr: {stderr}"
        return False, error_message

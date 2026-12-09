import subprocess
import random
import string

class CommandExecutor:
    @staticmethod
    def generate_random_string(length: int) -> str:
        """Generates a random string of the given length."""
        characters = string.ascii_letters + string.digits
        return ''.join(random.choice(characters) for _ in range(length))

    @staticmethod
    def is_integer(s: str) -> bool:
        """Checks if a given string is an integer."""
        if not s:
            return False
        return s.lstrip('-').isdigit()

    def execute_command(self, command: list[str]) -> tuple[int, str]:
        """
        Executes a command using subprocess and returns the exit code and output.

        Args:
            command: A list where the first element is the command and subsequent
                     elements are its arguments.

        Returns:
            A tuple containing (exit_code, output_or_error_message).
        """
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=False,
                encoding='utf-8'
            )
            if result.returncode == 0:
                return 0, result.stdout.strip()
            else:
                error_message = f"Command failed with exit code {result.returncode}.\nStderr: {result.stderr.strip()}"
                return result.returncode, error_message
        except FileNotFoundError:
            return 127, f"Error: Command not found. Check if '{command[0]}' is installed and in PATH."
        except Exception as e:
            return 1, f"An unexpected error occurred during execution: {e}"

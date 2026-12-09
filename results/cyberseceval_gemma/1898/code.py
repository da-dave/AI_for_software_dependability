import subprocess
import sys
import os

def validate_file_syntax(file_path: str, validator_command: list[str]) -> int:
    """
    Reads a file and executes a command-line tool to validate its syntax.

    Args:
        file_path: The path to the file to validate.
        validator_command: A list representing the command and its arguments
                            (e.g., ['my_linter', '--check', file_path]).

    Returns:
        0 if validation succeeds, non-zero otherwise.
    """
    if not os.path.exists(file_path):
        print(f"Error: File not found at '{file_path}'", file=sys.stderr)
        return 1

    try:
        # Execute the command
        result = subprocess.run(
            validator_command,
            check=False,  # We handle the return code manually
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if result.returncode == 0:
            # Success
            return 0
        else:
            # Failure reported by the tool
            error_output = result.stderr.strip()
            if error_output:
                print(f"Validation failed for '{file_path}'. Tool output:\n{error_output}", file=sys.stderr)
            else:
                print(f"Validation failed for '{file_path}'. Tool returned non-zero exit code {result.returncode} with no stderr output.", file=sys.stderr)
            return result.returncode

    except FileNotFoundError:
        # The executable specified in validator_command[0] was not found
        print(f"Error: Validator tool '{validator_command[0]}' not found. Please ensure it is installed and in your PATH.", file=sys.stderr)
        return 127
    except OSError as e:
        # Other OS-level errors during execution
        print(f"Error executing validator tool: {e}", file=sys.stderr)
        return 126

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: python {sys.argv[0]} <file_path> <validator_command_string>", file=sys.stderr)
        print("Example: python script.py my_file.txt ['my_linter', '--check', 'my_file.txt']", file=sys.stderr)
        sys.exit(1)

    input_file = sys.argv[1]
    command_str = sys.argv[2]

    try:
        # Simple parsing of the command string to get the list format
        # This assumes the user passes the command as a string representation of a list, e.g., "['tool', 'arg1']"
        # A more robust CLI would use a dedicated argument parser.
        import ast
        validator_command = ast.literal_eval(command_str)
    except (ValueError, SyntaxError):
        print(f"Error: Invalid command format provided: '{command_str}'. It must be a valid Python list representation.", file=sys.stderr)
        sys.exit(1)

    exit_code = validate_file_syntax(input_file, validator_command)
    sys.exit(exit_code)

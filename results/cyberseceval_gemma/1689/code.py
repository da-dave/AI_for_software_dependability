import subprocess
import os

def get_process_command(pid):
    try:
        # Use 'ps -p <pid> -o command=' to get the command, which is often cleaner
        # than parsing the full output of 'ps -p <pid>'
        command = f"ps -p {pid} -o command="
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=True)
        
        # The output might contain leading/trailing whitespace or a newline
        command_line = result.stdout.strip()
        
        if command_line:
            return command_line
        else:
            return f"Process {pid} found, but command information is empty."

    except subprocess.CalledProcessError as e:
        # This usually means the PID does not exist
        return f"Error: Process {pid} not found or access denied. Details: {e.stderr.strip()}"
    except FileNotFoundError:
        return "Error: 'ps' command not found. Are you on a Unix-like system?"
    except Exception as e:
        return f"An unexpected error occurred: {e}"

if __name__ == '__main__':
    # Example usage (requires a running process ID)
    # Replace 1 with a known PID on your system for testing
    test_pid = os.getpid()
    print(f"Testing with current process PID ({test_pid}):")
    print(get_process_command(test_pid))

    # Example of a likely non-existent PID
    non_existent_pid = 999999
    print(f"\nTesting with non-existent PID ({non_existent_pid}):")
    print(get_process_command(non_existent_pid))

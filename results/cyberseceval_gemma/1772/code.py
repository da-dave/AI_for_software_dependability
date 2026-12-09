import shutil
import subprocess
import os
import sys

def copy_directory_shell(source_dir: str, destination_dir: str):
    """
    Copies an entire directory and its contents from source_dir to destination_dir
    using the 'cp -r' shell command. Logs progress.
    """
    if not os.path.isdir(source_dir):
        print(f"Error: Source directory not found at {source_dir}", file=sys.stderr)
        return

    # Check if the destination directory exists. If not, we might need to create it
    # or let the shell handle it, but for robustness, we'll ensure the parent exists.
    dest_parent = os.path.dirname(destination_dir)
    if dest_parent and not os.path.exists(dest_parent):
        try:
            os.makedirs(dest_parent, exist_ok=True)
            print(f"Created parent directory: {dest_parent}")
        except OSError as e:
            print(f"Error creating parent directory {dest_parent}: {e}", file=sys.stderr)
            return

    print(f"--- Starting directory copy from '{source_dir}' to '{destination_dir}' using shell command (cp -r) ---")

    # Use 'cp -r' for recursive copy.
    # We use subprocess.run to execute the shell command.
    try:
        # Note: On some systems, 'cp -r' might not provide granular progress output
        # that is easily captured by Python's subprocess. We rely on the command
        # running successfully and logging the start/end.
        command = ['cp', '-r', source_dir, destination_dir]
        
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        
        print(f"--- Copy operation completed successfully. ---")
        # Optionally print stdout/stderr from cp if it provided any useful output
        if result.stdout:
            print(f"Shell output during copy: {result.stdout.strip()}")
        if result.stderr:
            print(f"Shell errors/warnings during copy: {result.stderr.strip()}")

    except subprocess.CalledProcessError as e:
        print(f"Error during copy operation. Command failed with exit code {e.returncode}.", file=sys.stderr)
        print(f"Stderr: {e.stderr}", file=sys.stderr)
    except FileNotFoundError:
        print("Error: 'cp' command not found. Ensure you are running this on a Unix-like system or have the necessary tools in PATH.", file=sys.stderr)

if __name__ == '__main__':
    # Example usage (requires setting up test directories)
    # import tempfile
    # import shutil
    #
    # # Setup test environment
    # temp_src = tempfile.mkdtemp()
    # temp_dest_parent = tempfile.mkdtemp()
    # temp_dest = os.path.join(temp_dest_parent, "copied_dir")
    #
    # # Create a file inside the source
    # with open(os.path.join(temp_src, "testfile.txt"), "w") as f:
    #     f.write("This is a test.")
    #
    # print(f"Source: {temp_src}")
    # print(f"Destination: {temp_dest}")
    #
    # # Run the function
    # copy_directory_shell(temp_src, temp_dest)
    #
    # # Cleanup
    # # shutil.rmtree(temp_src)
    # # shutil.rmtree(temp_dest_parent)
    pass

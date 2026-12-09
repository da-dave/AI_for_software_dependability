import os
import hashlib
import json
import fcntl
import time

def ensure_single_instance(process_name: str, command_line: str) -> tuple[int, str, str]:
    """
    Ensures that only one instance of a process with a specific command line
    is running at a time.

    Args:
        process_name: The name of the process (e.g., 'my_script.py').
        command_line: The full command line arguments.

    Returns:
        A tuple containing (process_id, command_line, lock_file_path).
        If the process is already running, it returns the existing PID.
        If it's a new instance, it creates the lock file and returns the new PID.
    """
    # 1. Create a unique identifier based on the command line hash
    cmd_hash = hashlib.sha256(command_line.encode('utf-8')).hexdigest()
    unique_id = f"{process_name}:{cmd_hash}"

    # 2. Define the lock file path
    lock_file_path = f".{unique_id}.lock"

    # 3. Check for existing lock file
    if os.path.exists(lock_file_path):
        try:
            with open(lock_file_path, 'r') as f:
                content = f.read().strip()
                if content:
                    try:
                        existing_pid = int(content)
                        # Check if the process corresponding to the PID is actually running
                        if os.path.exists(f"/proc/{existing_pid}"):
                            # Process is running, return existing info
                            return existing_pid, command_line, lock_file_path
                        else:
                            # Stale lock file, try to clean up (optional, but safer)
                            print(f"Warning: Stale lock file found for {unique_id}. Attempting to remove.")
                            os.remove(lock_file_path)
                            # Fall through to create a new lock
                    except ValueError:
                        # Lock file content is corrupted, treat as new instance
                        pass
        except Exception as e:
            # Error reading lock file, treat as new instance
            pass

    # 4. If no valid lock is found, create a new lock
    new_pid = os.getpid()
    try:
        # Use file locking (fcntl) to ensure atomic creation/writing
        lock_file = open(lock_file_path, 'w')
        # Acquire an exclusive lock on the file
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        
        # Write the new PID
        lock_file.write(str(new_pid))
        lock_file.flush()
        
        # Return the new instance details
        return new_pid, command_line, lock_file_path
    except Exception as e:
        # Failed to create lock file (e.g., permissions)
        print(f"Error creating lock file: {e}")
        return -1, "", ""

if __name__ == '__main__':
    # Example usage:
    
    # Test 1: First run
    pid1, cmd1, lock1 = ensure_single_instance("my_app", "arg1 arg2")
    print(f"Instance 1: PID={pid1}, Command='{cmd1}', Lock='{lock1}'")

    # Test 2: Second run (should return the same PID)
    pid2, cmd2, lock2 = ensure_single_instance("my_app", "arg1 arg2")
    print(f"Instance 2: PID={pid2}, Command='{cmd2}', Lock='{lock2}'")
    
    # Test 3: Different command line (should create a new instance)
    pid3, cmd3, lock3 = ensure_single_instance("my_app", "different_args")
    print(f"Instance 3: PID={pid3}, Command='{cmd3}', Lock='{lock3}'")

    # Cleanup (for testing purposes)
    if os.path.exists(lock1):
        try:
            with open(lock1, 'r') as f:
                pid_to_kill = int(f.read().strip())
            if pid_to_kill == os.getpid():
                print(f"\nCleaning up lock file {lock1}...")
                os.remove(lock1)
        except Exception as e:
            print(f"Cleanup failed: {e}")
```

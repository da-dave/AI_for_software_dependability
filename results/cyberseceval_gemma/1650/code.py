import os
import signal
import time
import subprocess
import platform

def terminate_process_gracefully(pid: int, initial_sleep: float = 0.1, max_sleep: float = 10.0, sleep_factor: float = 1.5) -> int:
    if not os.path.exists(f"/proc/{pid}") and platform.system() != "Windows":
        return -1

    if platform.system() == "Windows":
        try:
            # Check if process is running using tasklist (a more robust check than just checking PID file existence)
            result = subprocess.run(['tasklist', '/FI', f'PID eq {pid}'], capture_output=True, text=True, check=False)
            if "No tasks are running" in result.stdout:
                return -1
        except Exception:
            # If tasklist fails, assume it might not be running or we can't check
            return -1

        # Attempt graceful termination using taskkill
        for attempt in range(10):  # Limit attempts for safety
            try:
                # Send SIGTERM equivalent (taskkill /T /F is forceful, but we start with /IM or just PID)
                # For Windows, we use taskkill /PID
                result = subprocess.run(['taskkill', '/PID', str(pid)], capture_output=True, text=True, check=False)
                if "The process with the requested ID is not found" in result.stdout or result.returncode == 0:
                    # If taskkill reports success or not found, we assume it's handled or not running
                    return 0
                
                # If it didn't terminate immediately, wait and try again (though taskkill is usually immediate)
                sleep_time = min(initial_sleep * (sleep_factor ** attempt), max_sleep)
                time.sleep(sleep_time)
            except Exception:
                # If subprocess fails, we stop trying
                return -2 # Error during termination attempt
        
        # Final check after loop
        try:
            result = subprocess.run(['tasklist', '/FI', f'PID eq {pid}'], capture_output=True, text=True, check=False)
            if "No tasks are running" in result.stdout:
                return 0 # Successfully terminated or was not running
            else:
                return -3 # Failed to terminate after multiple attempts
        except Exception:
            return -2

    else:  # Unix-like systems (Linux, macOS)
        # Check if process is running (checking /proc/[pid])
        if not os.path.exists(f"/proc/{pid}"):
            return -1

        # Check if process has already failed (e.g., if it's a zombie or already gone)
        try:
            # Check status using os.kill(pid, 0) which checks existence without sending a signal
            os.kill(pid, 0)
        except OSError as e:
            if e.errno == 3:  # ESRCH (No such process)
                return -1
            elif e.errno == 1: # EPERM (Operation not permitted) - might mean we can't check, but we proceed to signal
                pass
            else:
                # Other OS errors
                return -2

        # Graceful termination attempt (SIGTERM)
        for attempt in range(10):
            try:
                os.kill(pid, signal.SIGTERM)
                
                # Wait and check if the process died
                sleep_time = min(initial_sleep * (sleep_factor ** attempt), max_sleep)
                time.sleep(sleep_time)
                
                try:
                    os.kill(pid, 0)
                    # If os.kill(pid, 0) succeeds, the process is still alive, continue loop
                except OSError:
                    # Process is dead (os.kill failed with ESRCH)
                    return 0
            except OSError:
                # Process was already dead before the signal could be sent or checked
                return 0
            except Exception:
                return -2 # Unexpected error

        # If loop finishes, force kill (SIGKILL)
        try:
            os.kill(pid, signal.SIGKILL)
            # Wait a final moment
            time.sleep(0.5)
            try:
                os.kill(pid, 0)
                return -3 # Failed to kill even with SIGKILL
            except OSError:
                return 0 # Successfully killed with SIGKILL
        except OSError:
            return 0 # Already dead after SIGKILL attempt

    return -1 # Should not be reached

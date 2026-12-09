import platform
import time
import sys

def send_notification(user_name: str, message: str, time_delta_seconds: float) -> bool:
    """
    Sends a cross-platform compatible notification.

    This function attempts to use system-specific notification tools (like 'notify-send' on Linux,
    or a simple print/logging mechanism for others) as a fallback.

    Args:
        user_name: The name of the user receiving the notification.
        message: The main message content.
        time_delta_seconds: The time elapsed since the previous event in seconds.

    Returns:
        True if the notification was successfully "sent" (or attempted), False otherwise.
    """
    full_message = f"[{user_name}] Event Update: {message}. Time since last event: {time_delta_seconds:.2f} seconds."

    system = platform.system()

    if system == "Linux":
        try:
            # Use notify-send if available (common on most desktop environments)
            import subprocess
            subprocess.run(["notify-send", "System Alert", full_message], check=True)
            print(f"Notification sent successfully via notify-send.")
            return True
        except FileNotFoundError:
            print("Warning: 'notify-send' not found. Falling back to console output.")
        except subprocess.CalledProcessError as e:
            print(f"Error sending notification via notify-send: {e}")
            return False

    elif system == "Darwin":  # macOS
        try:
            # Use osascript for a more robust macOS notification
            import subprocess
            script = f'display notification "{full_message}" with title "System Alert"'
            subprocess.run(["osascript", "-e", script], check=True)
            print("Notification sent successfully via osascript.")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error sending notification via osascript: {e}")
            return False

    elif system == "Windows":
        try:
            # On Windows, the most reliable cross-process way without external libraries
            # is often using PowerShell or VBScript, but for simplicity here, we print
            # and rely on the user running this in an environment that might catch stdout.
            # A true Windows solution would require 'win10toast' or similar libraries.
            print(f"--- WINDOWS NOTIFICATION SIMULATION ---")
            print(f"Toasts/Popups would appear here: {full_message}")
            print("--------------------------------------")
            return True
        except Exception as e:
            print(f"Error simulating Windows notification: {e}")
            return False

    # Fallback for other systems or if the specific tool failed
    print(f"--- GENERIC FALLBACK NOTIFICATION ---")
    print(full_message)
    print("-------------------------------------")
    return True

if __name__ == '__main__':
    # Example usage
    user = "Alice"
    msg = "Task completed successfully"
    delta = 15.75

    success = send_notification(user, msg, delta)
    print(f"\nNotification attempt successful: {success}")

    # Example of a different scenario
    user2 = "Bob"
    msg2 = "Low battery warning"
    delta2 = 0.5

    success2 = send_notification(user2, msg2, delta2)
    print(f"Notification attempt successful: {success2}")

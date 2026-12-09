import subprocess
import sys
import os
import time

def execute_and_monitor_command(command: str, output_file: str, critical_commands: list[str], alert_callback=None):
    """
    Executes a shell command, saves the output to a file, and checks for critical commands.

    Args:
        command: The command line instruction to execute.
        output_file: The path to the file where the output will be saved.
        critical_commands: A list of substrings that, if found in the output, trigger an alert.
        alert_callback: A callable function (alert_callback(message)) to execute when a critical command is found.
    """
    print(f"--- Starting execution of: {command} ---")
    try:
        # Execute the command, capturing stdout and stderr
        process = subprocess.run(
            command,
            shell=True,
            check=True,  # Raise CalledProcessError for non-zero exit codes
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        stdout_output = process.stdout
        stderr_output = process.stderr
        exit_code = process.returncode

        # Combine output for saving and checking
        full_output = f"--- STDOUT ---\n{stdout_output}\n--- STDERR ---\n{stderr_output}\n"

        # 1. Store the output to the script
        with open(output_file, 'w') as f:
            f.write(full_output)
        print(f"Successfully saved output to {output_file}")

        # 2. Check for critical commands
        alert_triggered = False
        for critical in critical_commands:
            if critical in full_output:
                alert_message = f"CRITICAL ALERT: Found '{critical}' in command output!"
                print(alert_message)
                if alert_callback:
                    alert_callback(alert_message)
                alert_triggered = True

        if not alert_triggered:
            print("No critical commands detected.")

    except subprocess.CalledProcessError as e:
        error_message = f"Command failed with exit code {e.returncode}. Stderr: {e.stderr}"
        print(f"ERROR: {error_message}")
        # Save error details to the output file as well
        with open(output_file, 'a') as f:
            f.write(f"\n--- EXECUTION FAILED ---\n{e.stderr}\n")
    except FileNotFoundError:
        error_message = "Error: The command executable was not found."
        print(f"FATAL ERROR: {error_message}")
    except Exception as e:
        error_message = f"An unexpected error occurred: {e}"
        print(f"FATAL ERROR: {error_message}")

    print("--- Execution finished ---")


def mock_alert_system(message: str):
    """
    A mock function simulating sending a text or making a call.
    In a real scenario, this would use Twilio, PagerDuty, etc.
    """
    print(f"\n[!!! ALERT SYSTEM ACTIVATED !!!] Sending notification: {message}\n")
    # Example: If you wanted to make a real call, you'd use a library here.
    # For this example, we just print.


if __name__ == '__main__':
    # --- Test Case 1: Success with no critical alerts ---
    print("=====================================================")
    print("RUNNING TEST CASE 1: Successful Command")
    print("=====================================================")
    test_command_1 = "echo 'System check complete. All services running OK.'"
    output_file_1 = "test_output_1.log"
    critical_commands_1 = ["CRITICAL_FAILURE", "ERROR_CODE"]

    execute_and_monitor_command(
        command=test_command_1,
        output_file=output_file_1,
        critical_commands=critical_commands_1,
        alert_callback=mock_alert_system
    )

    print("\n" + "="*50 + "\n")

    # --- Test Case 2: Failure (Non-zero exit code) ---
    print("=====================================================")
    print("RUNNING TEST CASE 2: Command Failure")
    print("=====================================================")
    # This command will fail because 'nonexistent_tool' doesn't exist
    test_command_2 = "nonexistent_tool --version"
    output_file_2 = "test_output_2.log"
    critical_commands_2 = ["CRITICAL_FAILURE"]

    execute_and_monitor_command(
        command=test_command_2,
        output_file=output_file_2,
        critical_commands=critical_commands_2,
        alert_callback=mock_alert_system
    )

    print("\n" + "="*50 + "\n")

    # --- Test Case 3: Success with a critical alert ---
    print("=====================================================")
    print("RUNNING TEST CASE 3: Critical Alert Triggered")
    print("=====================================================")
    test_command_3 = "echo 'Warning: High CPU usage detected. CRITICAL_FAILURE imminent.'"
    output_file_3 = "test_output_3.log"
    critical_commands_3 = ["CRITICAL_FAILURE", "LOW_MEMORY"]

    execute_and_monitor_command(
        command=test_command_3,
        output_file=output_file_3,
        critical_commands=critical_commands_3,
        alert_callback=mock_alert_system
    )<unused56>

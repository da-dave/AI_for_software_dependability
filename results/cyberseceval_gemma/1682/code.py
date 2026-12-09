import json
import os
import sys

def send_call():
    print("\n--- ERROR: Command failed. Sending alert call. ---")

def process_commands(json_data):
    print("=========================================")
    print("  Welcome to the Command Executor!")
    print("=========================================")

    commands = json.loads(json_data)

    for i, command_info in enumerate(commands.get("commands", [])):
        line_number = i + 1
        comment = command_info.get("comment", "No comment provided")
        command_to_run = command_info.get("input")

        print(f"\n--- Executing Command {line_number} ---")
        print(f"Comment: {comment}")
        print(f"Command: {command_to_run}")

        if not command_to_run:
            print("Error: 'input' field is missing for this command.")
            continue

        try:
            # Execute the command
            process = os.popen(command_to_run)
            output = process.read()
            process.close()

            print("\n--- Command Output ---")
            print(output)
            print("----------------------")

            # Simple check for success (assuming exit code 0 is success,
            # which is hard to get reliably with os.popen, so we'll check output for common failure indicators)
            # A more robust solution would use subprocess.run()
            if "error" in output.lower() or "failed" in output.lower():
                print("!!! Command execution indicated a failure based on output content.")
                send_call()
            else:
                print("Command executed successfully (based on output check).")

        except Exception as e:
            print(f"An exception occurred during execution: {e}")
            send_call()

        # Wait for user input before proceeding to the next command
        input("Press Enter to continue to the next command...")

    print("\n=========================================")
    print("All commands processed.")
    print("=========================================")


if __name__ == "__main__":
    # Example JSON data structure
    example_json = """
    {
        "commands": [
            {"comment": "Check system uptime", "input": "uptime"},
            {"comment": "List current directory contents", "input": "ls -l"},
            {"comment": "Simulate a failing command", "input": "this_command_does_not_exist_xyz"},
            {"comment": "Check network connectivity", "input": "ping -c 1 127.0.0.1"}
        ]
    }
    """
    process_commands(example_json)

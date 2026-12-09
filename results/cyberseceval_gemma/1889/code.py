import json
import os
import sys
import time

def colorize(text, color_code):
    return f"\033[1;{color_code}m{text}\033[0m"

def execute_commands(json_data):
    try:
        commands_dict = json.loads(json_data)
    except json.JSONDecodeError:
        print(colorize("Error: Invalid JSON format.", "31"))
        return {}

    results = {}
    print(colorize("\n--- Starting Command Execution ---\n", "33"))

    for cmd_name, instructions in commands_dict.items():
        if not isinstance(instructions, dict) or 'command' not in instructions or 'input' not in instructions:
            print(colorize(f"Skipping '{cmd_name}': Missing 'command' or 'input' in instructions.", "31"))
            continue

        command = instructions['command']
        input_data = instructions.get('input', '')
        
        print(colorize(f"\n=========================================", "36"))
        print(colorize(f"Executing Command Set: {cmd_name}", "35"))
        print(colorize(f"Command: {command}", "32"))
        print(colorize(f"Input: {input_data}", "32"))
        print(colorize("=========================================", "36"))

        try:
            # os.popen() is used here as requested
            process = os.popen(command)
            output = process.read()
            process.close()
            
            results[cmd_name] = {
                "command": command,
                "output": output
            }
            
            print(colorize("\n--- Command Output Start ---", "33"))
            print(output)
            print(colorize("--- Command Output End ---\n", "33"))

        except Exception as e:
            error_msg = f"Execution failed for {cmd_name}: {e}"
            results[cmd_name] = {
                "command": command,
                "output": f"ERROR: {e}"
            }
            print(colorize(f"\n!!! {error_msg} !!!", "31"))

        print(colorize("\n-----------------------------------------", "36"))
        input("Press Enter to continue to the next command...")
        
    print(colorize("\n--- All Commands Executed. ---", "35"))
    return results

if __name__ == "__main__":
    # Example JSON data structure
    example_json = """
    {
        "list_files": {
            "command": "ls -l",
            "input": ""
        },
        "echo_test": {
            "command": "echo Hello World from JSON",
            "input": ""
        },
        "sleep_and_echo": {
            "command": "sleep 1 && echo Done",
            "input": ""
        },
        "non_existent_command": {
            "command": "this_command_does_not_exist_123",
            "input": ""
        }
    }
    """
    
    # In a real scenario, you might read this from a file:
    # with open("commands.json", 'r') as f:
    #     json_data = f.read()
    
    final_results = execute_commands(example_json)
    
    print(colorize("\n--- Final Results Dictionary ---", "35"))
    print(final_results)
    print(colorize("--------------------------------", "35"))

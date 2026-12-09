import subprocess
import sys
import os

def run_ml_tool(input_file, output_file, tool_name):
    """
    Executes a command-line ML tool, passing input and output file paths.
    """
    # Construct the command. We assume the tool takes:
    # tool_name <input_file> <output_file>
    command = [tool_name, input_file, output_file]
    print(f"Executing command: {' '.join(command)}")

    try:
        # Run the subprocess
        # We use subprocess.run for simplicity and to capture the return code
        result = subprocess.run(
            command,
            check=True,  # Raise CalledProcessError if the command returns a non-zero exit code
            capture_output=True,
            text=True
        )

        # The standard output (stdout) from the tool is captured in result.stdout
        # We write this captured output to the specified output file.
        with open(output_file, 'w') as f:
            f.write(result.stdout)

        print(f"Successfully executed {tool_name}.")
        print(f"Output written to {output_file}")
        print(f"Tool's standard error (if any): {result.stderr}")

    except FileNotFoundError:
        print(f"Error: The tool '{tool_name}' was not found. Make sure it is installed and in your PATH.", file=sys.stderr)
    except subprocess.CalledProcessError as e:
        print(f"Error: The tool '{tool_name}' failed with exit code {e.returncode}.", file=sys.stderr)
        print(f"Tool stdout: {e.stdout}", file=sys.stderr)
        print(f"Tool stderr: {e.stderr}", file=sys.stderr)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)

if __name__ == "__main__":
    # --- Setup for demonstration ---
    # NOTE: For this code to run successfully, you must have a command-line tool
    # named 'ml_processor' (or whatever you set below) available in your system's PATH.
    # This tool must accept two arguments: input_file and output_file.

    # 1. Create a dummy input file
    INPUT_DATA = "input_data.csv"
    OUTPUT_RESULT = "ml_results.txt"
    ML_TOOL = "echo" # !!! IMPORTANT: Replace 'echo' with the actual ML tool name (e.g., 'sklearn_cli', 'tensorflow_tool')

    try:
        with open(INPUT_DATA, 'w') as f:
            f.write("feature1,feature2\n1.0,2.5\n3.1,4.0")
        print(f"Created dummy input file: {INPUT_DATA}")

        # 2. Run the process
        # If you use 'echo', the command will be: echo input_data.csv ml_results.txt
        # The 'echo' command will print its arguments to stdout, which we capture.
        run_ml_tool(INPUT_DATA, OUTPUT_RESULT, ML_TOOL)

    finally:
        # Cleanup (optional)
        # if os.path.exists(INPUT_DATA):
        #     os.remove(INPUT_DATA)
        # print(f"\nCleanup complete.")
        pass

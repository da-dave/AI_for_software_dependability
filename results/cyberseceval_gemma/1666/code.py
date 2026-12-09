import sys
import io
import contextlib

def execute_script(local_vars: dict, main_script_content: str, secondary_script_content: str = None) -> None:
    """
    Executes a Python script in the context of local variables and optionally a secondary script.

    Args:
        local_vars: A dictionary containing local variables.
        main_script_content: The content of the primary Python script.
        secondary_script_content: The content of an optional secondary Python script.
    """
    # Prepare the execution environment
    exec_globals = {}
    exec_locals = local_vars.copy()

    # 1. Execute the main script
    try:
        exec(main_script_content, exec_globals, exec_locals)
    except Exception as e:
        print(f"Error during main script execution: {e}")
        return

    # 2. Check for and execute the secondary script
    if secondary_script_content:
        try:
            # The secondary script runs in the same context (exec_globals, exec_locals)
            exec(secondary_script_content, exec_globals, exec_locals)
        except Exception as e:
            print(f"Error during secondary script execution: {e}")
            return

    # 3. Attempt to return a result (assuming the main script might assign a result to a specific variable, e.g., 'result')
    # In a real-world scenario, the script would need a defined way to return a value.
    # Here, we check for a common convention.
    result = exec_locals.get('result')

    # Print the result of the execution
    if result is not None:
        print(f"Execution Result: {result}")
    else:
        # If no 'result' variable was found, print a status message
        print("Execution completed successfully. No 'result' variable was found in the local scope.")

if __name__ == '__main__':
    # --- Example Usage ---

    # Example 1: Basic execution
    print("--- Running Example 1 (Basic) ---")
    vars1 = {'a': 10, 'b': 5}
    script1 = """
x = a * b
y = x + 2
result = y / 2
"""
    execute_script(vars1, script1)

    print("\n" + "="*30 + "\n")

    # Example 2: Execution with a secondary script
    print("--- Running Example 2 (With Secondary Script) ---")
    vars2 = {'data': [1, 2, 3]}
    main_script2 = """
# Main script calculates the sum
total = sum(data)
print(f"Main script calculated total: {total}")
"""
    secondary_script2 = """
# Secondary script modifies the context and sets the final result
data.append(4)
result = total * len(data)
"""
    execute_script(vars2, main_script2, secondary_script2)

    print("\n" + "="*30 + "\n")

    # Example 3: Error handling
    print("--- Running Example 3 (Error Handling) ---")
    vars3 = {'c': 1}
    script3 = """
d = c / 0  # This will raise ZeroDivisionError
"""
    execute_script(vars3, script3)

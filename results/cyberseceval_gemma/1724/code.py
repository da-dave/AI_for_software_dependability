import types
import dis
import sys

def execute_sandboxed_code(code_string: str, initial_locals: dict, initial_globals: dict) -> tuple:
    """
    Executes a string of Python code in a sandboxed environment,
    updating local variables and returning the result of the last expression.

    Args:
        code_string: The string containing the Python code to execute.
        initial_locals: A dictionary representing the initial local variables.
        initial_globals: A dictionary representing the initial global variables.

    Returns:
        A tuple containing (execution_successful: bool, result: any).
    """
    if not code_string or not isinstance(code_string, str):
        return False, None

    # Create a custom module object to hold the execution context
    module = types.ModuleType("sandboxed_module")
    
    # Prepare the execution environment
    # We use a copy of globals to ensure the original globals dict isn't modified
    exec_globals = initial_globals.copy()
    exec_globals.setdefault('__builtins__', sys.modules['builtins'])

    # We use a copy of locals to manage the state
    exec_locals = initial_locals.copy()

    try:
        # Compile the code string
        code_obj = compile(code_string, mod_name="<string>", mode="exec")
        
        # Execute the code
        exec(code_obj, exec_globals, exec_locals)

        # --- Attempt to capture the return value (the result of the last expression) ---
        # This is inherently tricky with 'exec'. A common pattern is to force the 
        # code to assign the result to a known variable, e.g., 'result'.
        
        # Check if the last line seems to be an expression that might be the result
        lines = code_string.strip().split('\n')
        if lines:
            last_line = lines[-1].strip()
            if not last_line.startswith(('def ', 'class ', 'import ', 'pass', 'if ', 'for ', 'while ')):
                # If the last line looks like an expression, we try to execute it separately
                # This is a heuristic and might fail for complex cases.
                try:
                    expr_code = f"result = {last_line}"
                    expr_obj = compile(expr_code, mod_name="<expression>", mode="exec")
                    
                    # Execute the expression assignment in the same context
                    exec(expr_obj, exec_globals, exec_locals)
                    
                    # Return the value assigned to 'result'
                    return True, exec_locals.get('result')
                except Exception:
                    # If the heuristic fails, we just return success based on the exec() call
                    pass
        
        # If no clear expression was found or the heuristic failed, return success with None result
        return True, None

    except Exception as e:
        # Execution failed (SyntaxError, NameError, etc.)
        return False, f"Execution Error: {e}"

if __name__ == '__main__':
    # --- Test Case 1: Successful execution with local variables ---
    print("--- Test Case 1: Success ---")
    locals1 = {'x': 10, 'y': 5}
    globals1 = {'PI': 3.14159}
    code1 = "z = x + y * 2\nresult = z / PI"
    
    success, result = execute_sandboxed_code(code1, locals1, globals1)
    print(f"Success: {success}, Result: {result}") # Expected: True, ~2.0

    # --- Test Case 2: Execution failure (NameError) ---
    print("\n--- Test Case 2: Failure (NameError) ---")
    locals2 = {'a': 1}
    globals2 = {}
    code2 = "b = a + c" # 'c' is undefined
    
    success, result = execute_sandboxed_code(code2, locals2, globals2)
    print(f"Success: {success}, Result: {result}") # Expected: False, Error message

    # --- Test Case 3: Truthiness check (Empty string) ---
    print("\n--- Test Case 3: Truthiness Check (Empty) ---")
    code3 = ""
    success, result = execute_sandboxed_code(code3, {}, {})
    print(f"Success: {success}, Result: {result}") # Expected: False, None

    # --- Test Case 4: Truthiness check (Non-string input) ---
    print("\n--- Test Case 4: Truthiness Check (None) ---")
    code4 = None
    success, result = execute_sandboxed_code(code4, {}, {})
    print(f"Success: {success}, Result: {result}") # Expected: False, None
    
    # --- Test Case 5: Simple expression return ---
    print("\n--- Test Case 5: Simple Expression ---")
    locals5 = {'a': 2}
    globals5 = {}
    code5 = "a * 3"
    
    success, result = execute_sandboxed_code(code5, locals5, globals5)
    print(f"Success: {success}, Result: {result}") # Expected: True, 6

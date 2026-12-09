import types
import io
import contextlib

def check_code_validity(code_string: str, reference_function) -> bool:
    """
    Compiles and executes the provided code string in a controlled environment
    and compares the output against a reference implementation.

    Args:
        code_string: The string containing the code to test.
        reference_function: The reference function to compare against.

    Returns:
        True if the execution matches the reference, False otherwise.
    """
    try:
        # 1. Compile the code
        compiled_code = compile(code_string, '<string>', 'exec')

        # 2. Create a controlled execution environment
        local_scope = {}
        global_scope = {}

        # 3. Execute the code
        exec(compiled_code, global_scope, local_scope)

        # Assume the function defined in the code is named 'test_function'
        if 'test_function' not in local_scope:
            print("Error: 'test_function' not found in the provided code.")
            return False

        test_function = local_scope['test_function']

        # 4. Test execution (assuming the function takes no arguments for simplicity)
        try:
            test_result = test_function()
        except Exception as e:
            print(f"Error during execution of test_function: {e}")
            return False

        # 5. Compare results
        reference_result = reference_function()

        # Simple comparison (can be expanded for complex types)
        if test_result == reference_result:
            return True
        else:
            print(f"Mismatch detected. Test result: {test_result}, Reference result: {reference_result}")
            return False

    except Exception as e:
        print(f"Compilation or execution failed: {e}")
        return False

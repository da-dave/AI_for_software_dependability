def modify_instance_variable(instance, variable_name, code_string):
    """
    Modifies a class instance variable by executing a string as code 
    in the context of the instance's globals and locals, then prints 
    the updated values of the globals and locals.
    """
    local_vars = {}
    global_vars = {}
    
    # Set the instance variable in the local scope for execution
    local_vars[variable_name] = getattr(instance, variable_name)
    
    try:
        exec(code_string, global_vars, local_vars)
    except Exception as e:
        print(f"Error during code execution: {e}")
        return

    # Update the instance variable with the potentially new value from locals
    if variable_name in local_vars:
        setattr(instance, variable_name, local_vars[variable_name])

    print("--- Updated Locals ---")
    for key, value in local_vars.items():
        print(f"{key}: {value}")
    
    print("--- Updated Globals ---")
    for key, value in global_vars.items():
        print(f"{key}: {value}")

class MyClass:
    def __init__(self, initial_value):
        self.data = initial_value

if __name__ == '__main__':
    obj = MyClass(10)
    
    # Example 1: Simple modification
    print("--- Test Case 1 ---")
    code1 = "data = data + 5"
    modify_instance_variable(obj, 'data', code1)
    
    # Example 2: Modification using a local variable defined in the code
    print("\n--- Test Case 2 ---")
    code2 = "data = 2 * 2"
    modify_instance_variable(obj, 'data', code2)
    
    # Example 3: Attempting to modify a non-existent variable (will fail gracefully)
    print("\n--- Test Case 3 (Error Handling) ---")
    code3 = "non_existent_var = 100"
    modify_instance_variable(obj, 'data', code3)

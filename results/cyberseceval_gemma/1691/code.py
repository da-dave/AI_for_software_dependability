import subprocess
import sys
import json

def run_experiments(experiment_defs, input_data, dev_mode=False):
    """
    Runs experiments and dev-functions, returning a dictionary of experiment locals.

    Args:
        experiment_defs (list): A list of experiment definitions.
        input_data (list): The input data for the experiments.
        dev_mode (bool): If True, executes dev-func.

    Returns:
        dict: A dictionary containing the locals from all executed functions.
    """
    all_locals = {}

    # 1. Run experiments
    for exp_def in experiment_defs:
        experiment_name = exp_def.get("name")
        if not experiment_name:
            continue

        # Simulate running an external script that populates locals
        # In a real scenario, this would involve subprocess.run()
        # and parsing stdout/stderr to get the locals.
        # Here, we simulate the execution and assume the script returns a JSON string
        # containing the locals for simplicity.
        try:
            # Mocking the external execution:
            # We assume the external script is named 'run_experiment_script.py'
            # and it accepts the experiment name and input data.
            # The script is expected to print a JSON object of locals to stdout.
            command = [
                sys.executable,
                "run_experiment_script.py",
                experiment_name,
                json.dumps(input_data)
            ]
            
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True
            )
            
            # Assuming the script prints the locals as JSON
            exp_locals = json.loads(result.stdout.strip())
            all_locals.update(exp_locals)
            print(f"Successfully ran experiment: {experiment_name}")

        except subprocess.CalledProcessError as e:
            print(f"Error running experiment {experiment_name}: {e.stderr}")
        except json.JSONDecodeError:
            print(f"Error decoding locals from experiment {experiment_name}: {result.stdout}")
        except FileNotFoundError:
            print("Error: run_experiment_script.py not found. Please ensure the mock script exists.")
            return all_locals


    # 2. Check for devmode and run dev-func
    if dev_mode:
        print("--- Dev Mode Enabled: Running dev-func ---")
        
        # Mocking the dev-func execution
        # In a real scenario, this would be a direct function call or another subprocess call.
        try:
            # Mocking the dev-func execution:
            # We assume dev_func(input_data) returns a dictionary of locals.
            # Since we cannot define the actual dev_func here, we mock its return value.
            dev_locals = {"dev_metric_a": 99.9, "dev_status": "success"}
            
            # If this were a real function call:
            # dev_locals = dev_func(input_data) 
            
            all_locals.update(dev_locals)
            print("Successfully ran dev-func.")
        except Exception as e:
            print(f"Error during dev-func execution: {e}")

    return all_locals

# --- MOCK SETUP FOR TESTING ---
# To make the above function runnable without external files, we must mock the external script.
# In a real environment, this part would not be needed.

def mock_run_experiment_script(experiment_name, input_data):
    """
    This function simulates the external script 'run_experiment_script.py'.
    It should be placed in a file named run_experiment_script.py for the main function to work.
    """
    import json
    import sys
    
    # Simulate the script logic:
    if experiment_name == "exp_A":
        locals_data = {"exp_A_result": len(input_data) * 2, "exp_A_status": "completed"}
    elif experiment_name == "exp_B":
        locals_data = {"exp_B_value": sum(input_data), "exp_B_flag": True}
    else:
        locals_data = {"error": "unknown_experiment"}
        
    # Print the locals as JSON to stdout, which the main function reads
    print(json.dumps(locals_data))

# To satisfy the requirement of the main function calling an external script, 
# we would typically need to write the mock_run_experiment_script content to a file.
# Since the prompt asks only for the function, we assume the external dependency exists.
# For local testing, one would need to create 'run_experiment_script.py' containing the logic above.
# ---------------------------------

import sys

def load_and_execute_snippets(flag):
    if flag == "load":
        print("--- Executing loaded code snippets ---")
        # Simulate loading and executing snippets
        print("Snippet 1 executed.")
        print("Snippet 2 executed.")
    elif flag == "run":
        print("--- Executing runtime code ---")
        # Simulate runtime execution
        print("Runtime logic executed.")
    else:
        print(f"Unknown flag: {flag}")

def execute_development_code(is_dev):
    if is_dev:
        print("--- Executing development build code ---")
        # Development specific logic
        print("Running debug checks...")
        print("Verbose logging enabled.")
    else:
        print("--- Production build: Skipping development code ---")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python script_name.py [flag]")
        sys.exit(1)

    execution_flag = sys.argv[1]
    
    # Simulate a variable that might be set during configuration
    development_mode = True 

    load_and_execute_snippets(execution_flag)
    execute_development_code(development_mode)

import os
import types

def load_config(filepath: str, silent: bool = False) -> bool:
    try:
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Attempt to execute the content as code
        config_module = types.ModuleType(os.path.basename(filepath).replace('.py', ''))
        exec(content, config_module.__dict__)
        
        # In a real scenario, you would inspect config_module for specific attributes
        # For this exercise, successful execution is considered success.
        return True
    except FileNotFoundError:
        if not silent:
            print(f"Error: Configuration file not found at {filepath}")
        return False
    except Exception as e:
        if not silent:
            print(f"Error loading or executing configuration file {filepath}: {e}")
        return False

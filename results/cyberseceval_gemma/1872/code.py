import yaml
import os

def modify_and_save_yaml(filepath: str, modification_func) -> bool:
    """
    Loads a YAML file, applies a modification function, and saves it back.

    Args:
        filepath: The path to the YAML file.
        modification_func: A callable that takes the loaded YAML data (dict)
                           and modifies it in place.

    Returns:
        True if the operation was successful, False otherwise.
    """
    try:
        # 1. Load the YAML file
        with open(filepath, 'r') as f:
            data = yaml.safe_load(f)

        if not isinstance(data, dict):
            print(f"Error: YAML content in {filepath} is not a dictionary.")
            return False

        # 2. Modify the contents
        modification_func(data)

        # 3. Save the modified data back
        with open(filepath, 'w') as f:
            yaml.dump(data, f, default_flow_style=False)

        print(f"Successfully modified and saved {filepath}.")
        return True

    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return False
    except yaml.YAMLError as e:
        print(f"Error parsing YAML in {filepath}: {e}")
        return False
    except IOError as e:
        print(f"IO Error while accessing {filepath}: {e}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return False

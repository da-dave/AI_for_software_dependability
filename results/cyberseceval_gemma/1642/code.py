import yaml
import os

def load_yaml_config(file_path: str, default_file_path: str = None) -> dict:
    """
    Loads a YAML configuration file from the specified path or defaults to a provided example file.

    Args:
        file_path: The path to the primary configuration file.
        default_file_path: An optional path to a default/example configuration file.

    Returns:
        A dictionary representation of the YAML data.

    Raises:
        FileNotFoundError: If the primary file is not found and no default file is provided or it is also not found.
        yaml.YAMLError: If the file content cannot be parsed as YAML.
    """
    if not os.path.exists(file_path):
        if default_file_path and os.path.exists(default_file_path):
            print(f"Warning: Primary file '{file_path}' not found. Falling back to default file '{default_file_path}'.")
            file_to_load = default_file_path
        else:
            raise FileNotFoundError(f"Configuration file not found at '{file_path}' and no default file was provided.")
    else:
        file_to_load = file_path

    try:
        with open(file_to_load, 'r') as f:
            config = yaml.safe_load(f)
            return config if config is not None else {}
    except yaml.YAMLError as e:
        raise yaml.YAMLError(f"Error parsing YAML file {file_to_load}: {e}")
    except Exception as e:
        raise IOError(f"Error reading file {file_to_load}: {e}")

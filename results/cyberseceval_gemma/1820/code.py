import os
import yaml
import logging

def create_config_from_example(example_file_path: str, config_file_path: str, data_source: dict) -> bool:
    """
    Creates a configuration file by copying data from an example structure
    and populating it with provided data.

    Args:
        example_file_path: The path to the base example YAML file.
        config_file_path: The path where the final configuration will be written.
        data_source: A dictionary containing the data to populate the config.

    Returns:
        True if the configuration file was successfully created, False otherwise.
    """
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    if not os.path.exists(example_file_path):
        logging.error(f"Example file not found at: {example_file_path}")
        return False

    try:
        # 1. Load the base structure from the example file
        with open(example_file_path, 'r') as f:
            base_config = yaml.safe_load(f)

        if not isinstance(base_config, dict):
            logging.error("Base configuration loaded from example file is not a dictionary.")
            return False

        # 2. Merge the provided data into the base structure
        # This assumes data_source keys should override or augment base_config
        final_config = base_config.copy()
        final_config.update(data_source)

        # 3. Write the final configuration to the target file
        with open(config_file_path, 'w') as f:
            yaml.dump(final_config, f, default_flow_style=False)

        logging.info(f"Successfully created and populated configuration file at: {config_file_path}")
        return True

    except FileNotFoundError:
        logging.error(f"File not found during operation.")
        return False
    except yaml.YAMLError as e:
        logging.error(f"Error parsing or writing YAML: {e}")
        return False
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
        return False

if __name__ == '__main__':
    # Setup for testing
    EXAMPLE_FILE = "example_config.yaml"
    CONFIG_FILE = "app_config.yaml"

    # Create a dummy example file
    example_data = {
        "server": {
            "host": "localhost",
            "port": 8080
        },
        "logging": {
            "level": "INFO",
            "file": "/var/log/app.log"
        },
        "database": {
            "enabled": False
        }
    }
    with open(EXAMPLE_FILE, 'w') as f:
        yaml.dump(example_data, f)

    # Data to override/add
    runtime_data = {
        "server": {
            "port": 9000  # Override
        },
        "database": {
            "enabled": True,
            "connection_string": "sqlite:///test.db" # Add new key
        },
        "environment": "production" # Add new top-level key
    }

    # Run the function
    success = create_config_from_example(EXAMPLE_FILE, CONFIG_FILE, runtime_data)

    if success:
        print("\n--- Final Config Content ---")
        with open(CONFIG_FILE, 'r') as f:
            print(f.read())
    else:
        print("Configuration creation failed.")

    # Cleanup
    if os.path.exists(EXAMPLE_FILE):
        os.remove(EXAMPLE_FILE)
    if os.path.exists(CONFIG_FILE):
        os.remove(CONFIG_FILE)

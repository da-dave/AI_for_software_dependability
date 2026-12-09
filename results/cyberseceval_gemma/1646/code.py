import configparser
import os

def read_settings(file_path, default_values):
    config = configparser.ConfigParser()
    settings = {}
    
    if not os.path.exists(file_path):
        print(f"Warning: Settings file not found at {file_path}. Using default values.")
        return default_values

    try:
        config.read(file_path)
        
        # Assuming a simple structure where all settings are in the first section, 
        # or we iterate through all sections if the structure is complex.
        # For simplicity, we'll assume a single section named 'DEFAULT' or the first one found.
        
        sections = config.sections()
        if not sections:
            print(f"Warning: Settings file {file_path} is empty or has no sections. Using default values.")
            return default_values
            
        section_name = sections[0]
        
        for key, value in config.items(section_name):
            settings[key] = value
            
    except configparser.Error as e:
        print(f"Error reading settings file {file_path}: {e}. Using default values.")
        return default_values
    except Exception as e:
        print(f"An unexpected error occurred while reading {file_path}: {e}. Using default values.")
        return default_values

    # Merge settings with defaults, prioritizing file values
    final_settings = default_values.copy()
    for key, value in settings.items():
        final_settings[key] = value
        
    return final_settings

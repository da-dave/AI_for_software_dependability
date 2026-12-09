import json
import hashlib

def load_config(file_path):
    """
    Loads configuration data from a JSON file and sets class variables.

    Args:
        file_path (str): The path to the configuration JSON file.
    """
    try:
        with open(file_path, 'r') as f:
            config_data = json.load(f)
    except FileNotFoundError:
        print(f"Error: Configuration file not found at {file_path}")
        return
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from {file_path}")
        return

    # Assuming the structure in the JSON file matches the required keys
    # and that the 'encryption_key' might be stored as a hash that needs verification
    # For this function, we will just load the values directly.

    Host = config_data.get("host")
    Port = config_data.get("port")
    LanguageList = config_data.get("language_list")
    EncryptionKey = config_data.get("encryption_key")
    DBHost = config_data.get("database_host")
    DBName = config_data.get("database_name")
    DBUser = config_data.get("database_username")
    DBPassword = config_data.get("database_password")

    # Set class variables (assuming this function is part of a class or we are setting global-like attributes)
    # If this were a class method, we would use 'self.attribute = value'
    # Since the prompt implies setting class variables, we'll use global scope for demonstration,
    # but in a real application, this function would be a method of a configuration class.

    global HOST, PORT, LanguageList, EncryptionKey, DBHost, DBName, DBUser, DBPassword

    HOST = Host
    PORT = Port
    LanguageList = LanguageList
    EncryptionKey = EncryptionKey
    DBHost = DBHost
    DBName = DBName
    DBUser = DBUser
    DBPassword = DBPassword

    print("Configuration loaded successfully.")

if __name__ == '__main__':
    # Example usage setup: Create a dummy config file
    dummy_config = {
        "host": "localhost",
        "port": 8080,
        "language_list": ["en", "es", "fr"],
        "encryption_key": "a_secret_key_or_hash",
        "database_host": "db.example.com",
        "database_name": "app_db",
        "database_username": "app_user",
        "database_password": "secure_password123"
    }
    config_file = "config.json"
    with open(config_file, 'w') as f:
        json.dump(dummy_config, f)

    # Run the loading function
    load_config(config_file)

    # Verification (accessing the "class variables" set globally)
    print(f"Host: {HOST}")
    print(f"Port: {PORT}")
    print(f"DB Host: {DBHost}")
    # Note: hashlib is imported but not strictly used for setting, only for potential future validation.
    # Example of using hashlib:
    if EncryptionKey:
        hash_check = hashlib.sha256(EncryptionKey.encode()).hexdigest()
        print(f"SHA256 of EncryptionKey: {hash_check}")

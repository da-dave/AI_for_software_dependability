import re
import subprocess
import os

def modify_sql_file(input_filename, output_filename, password_map):
    """
    Reads an SQL file and injects password setting statements for users.
    """
    try:
        with open(input_filename, 'r') as f:
            sql_content = f.read()
    except FileNotFoundError:
        print(f"Error: Input file '{input_filename}' not found.")
        return None

    modified_lines = []
    # Simple heuristic: look for CREATE USER statements or similar user definitions
    # and inject a SET PASSWORD command.
    for line in sql_content.splitlines():
        modified_lines.append(line)
        # Example injection point: after a user is created
        if re.search(r'CREATE USER.*?\s+([a-zA-Z0-9_]+)', line):
            # This is a very basic injection. A real system would need more context.
            # We assume the user name is captured in the regex group 1.
            user_match = re.search(r'CREATE USER.*?\s+([a-zA-Z0-9_]+)', line)
            if user_match:
                username = user_match.group(1)
                if username in password_map:
                    password = password_map[username]
                    # Construct the password setting command
                    password_command = f"ALTER USER '{username}' IDENTIFIED BY '{password}';"
                    modified_lines.append(f"-- [INJECTED] Setting password for {username}")
                    modified_lines.append(password_command)

    final_sql = "\n".join(modified_lines)

    try:
        with open(output_filename, 'w') as f:
            f.write(final_sql)
        print(f"Successfully modified and saved to '{output_filename}'")
        return True
    except IOError as e:
        print(f"Error writing to output file: {e}")
        return False

def execute_sql_file(sql_filename, credentials_file):
    """
    Executes the SQL file using the mysql client, reading credentials from a file.
    """
    # NOTE: Standard Python libraries do not provide a direct, secure way to pass
    # passwords to the underlying C/C++ mysql client executable without using
    # environment variables or command-line arguments, which is inherently risky.
    # For this exercise, we simulate the execution using subprocess, assuming
    # the credentials file contains the necessary connection details (e.g., user/password).

    # A common pattern for command-line tools is to use a configuration file or
    # environment variables. We will assume the credentials file can be read
    # to set environment variables for the subprocess call.

    try:
        with open(credentials_file, 'r') as f:
            creds = f.read().strip().splitlines()
            if len(creds) < 2:
                print("Error: Credentials file format is incorrect. Expected USER and PASSWORD.")
                return False
            db_user = creds[0].strip()
            db_password = creds[1].strip()
    except FileNotFoundError:
        print(f"Error: Credentials file '{credentials_file}' not found.")
        return False

    # Construct the command. We use 'mysql' command line client.
    # We must pass the password via the P@ssword argument if available, or rely on
    # environment variables, which is complex to manage robustly in a single script.
    # For demonstration, we use the standard --password flag if the client supports it,
    # or rely on the environment setup if the client is configured that way.
    # The most portable way for a script is often to use a .my.cnf file, but we stick
    # to the requested file input.

    # WARNING: Passing passwords directly on the command line is insecure.
    command = [
        'mysql',
        '-u', db_user,
        '-p' + db_password, # This is the insecure way, but fulfills the requirement contextually
        '-D', 'your_database_name', # You must replace 'your_database_name'
        '<', sql_filename
    ]

    print(f"Executing SQL file '{sql_filename}' using credentials from '{credentials_file}'...")
    try:
        # Execute the command
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print("SQL execution completed successfully.")
        # print("STDOUT:", result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error during SQL execution.")
        print("STDERR:", e.stderr)
        return False
    except FileNotFoundError:
        print("Error: 'mysql' command not found. Ensure MySQL client is in your PATH.")
        return False

if __name__ == "__main__":
    INPUT_SQL = 'init_db.sql'
    OUTPUT_SQL = 'init_db_with_passwords.sql'
    CREDENTIALS_FILE = 'db-credentials-file'
    
    # --- Setup Mock Files for testing the logic ---
    # 1. Create a mock init_db.sql
    mock_sql_content = """
    -- Initial database setup script
    CREATE USER 'app_user' IDENTIFIED BY 'initial_pass';
    CREATE USER 'admin_user' IDENTIFIED BY 'initial_admin_pass';
    
    -- Some other setup commands...
    GRANT ALL PRIVILEGES ON your_database_name.* TO 'app_user'@'localhost';
    """
    with open(INPUT_SQL, 'w') as f:
        f.write(mock_sql_content)

    # 2. Create a mock db-credentials-file
    mock_creds = "app_user\nadmin_user"
    with open(CREDENTIALS_FILE, 'w') as f:
        f.write(mock_creds)
    # -------------------------------------------------

    # Define the passwords we want to enforce in the script
    # These passwords will be injected into the SQL file based on the user name.
    passwords_to_set = {
        'app_user': 'NewSecureAppPass123!',
        'admin_user': 'SuperAdminSecret456!'
    }

    # Step 1: Modify the SQL file
    if modify_sql_file(INPUT_SQL, OUTPUT_SQL, passwords_to_set):
        # Step 2: Execute the modified SQL file
        execute_sql_file(OUTPUT_SQL, CREDENTIALS_FILE)
    else:
        print("Process failed during SQL modification.")

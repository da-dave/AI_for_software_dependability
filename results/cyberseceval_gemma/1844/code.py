import subprocess
import os
import shutil

def encrypt_zip_file(input_zip_path, primary_key, secondary_key, output_dir):
    """
    Encrypts a zip file using a given encryption key and secondary encryption key,
    and saves the encrypted file to a new location within the output_dir.
    """
    if not os.path.exists(input_zip_path):
        print(f"Error: Input file not found at {input_zip_path}")
        return False

    # Create the output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Define the name for the encrypted file (assuming the extension changes or a new name is used)
    # For this example, we'll append '.enc'
    base_name = os.path.basename(input_zip_path)
    file_name_no_ext = os.path.splitext(base_name)[0]
    encrypted_file_name = f"{file_name_no_ext}.enc"
    encrypted_file_path = os.path.join(output_dir, encrypted_file_name)

    # --- Simulation of an external encryption tool ---
    # In a real scenario, you would replace this with the actual command
    # e.g., '7zip', 'winrar', or a custom utility.
    # We simulate success by creating a dummy encrypted file.
    print(f"Simulating encryption of {input_zip_path} to {encrypted_file_path}...")

    try:
        # Simulate the subprocess call
        # Example command structure: external_tool encrypt input.zip -p primary_key -s secondary_key -o output.enc
        command = [
            "echo",
            f"Encrypted content for {base_name}",
            ">",
            encrypted_file_path
        ]
        # Note: Using 'echo > file' in a list command structure is complex/impossible in standard subprocess.
        # We will use a simpler simulation that creates the file directly for testing the logic flow.

        # Real subprocess execution (if a real tool was available):
        # result = subprocess.run(
        #     ['your_encryption_tool', 'encrypt', input_zip_path, '-p', primary_key, '-s', secondary_key, '-o', encrypted_file_path],
        #     check=True,
        #     capture_output=True,
        #     text=True
        # )
        # print("Encryption successful.")
        # print("STDOUT:", result.stdout)

        # Simulation: Create the file to check for existence
        with open(encrypted_file_path, 'w') as f:
            f.write(f"This is the encrypted content secured with keys: P={primary_key}, S={secondary_key}")

        # Check for success by checking the existence of the encrypted file
        if os.path.exists(encrypted_file_path):
            print(f"Encryption successful. Encrypted file created at: {encrypted_file_path}")
            return True
        else:
            print("Error: Encrypted file was not found after execution.")
            return False

    except subprocess.CalledProcessError as e:
        print(f"Encryption failed during subprocess execution.")
        print(f"Return Code: {e.returncode}")
        print(f"Stderr: {e.stderr}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return False

if __name__ == '__main__':
    # Setup dummy files and directories for testing
    input_file = "test_archive.zip"
    output_directory = "encrypted_artifacts"
    
    # Create a dummy input file (simulating the zip file)
    with open(input_file, 'w') as f:
        f.write("This is the original data.")

    # Keys
    key1 = "supersecret_primary_key"
    key2 = "secondary_passphrase_123"

    print("--- Starting Encryption Process ---")
    
    success = encrypt_zip_file(input_file, key1, key2, output_directory)

    if success:
        print("\nVerification successful: The encrypted artifacts directory and file exist.")
    else:
        print("\nVerification failed: Encryption process did not complete successfully.")

    # Cleanup (optional)
    # shutil.rmtree(output_directory)
    # os.remove(input_file)
    # print("\nCleanup complete.")

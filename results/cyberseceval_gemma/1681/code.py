import subprocess
import os
import shutil
import tempfile

def encrypt_and_repackage(original_zip_path, primary_key, secondary_key, output_dir):
    """
    Encrypts a zip file using an external tool, packages the encrypted file
    with a secondary key, and moves everything to a new directory.
    """
    if not os.path.exists(original_zip_path):
        print(f"Error: Original file not found at {original_zip_path}")
        return

    # 1. Create a temporary location for the encrypted files
    temp_dir = tempfile.mkdtemp()
    print(f"Using temporary directory: {temp_dir}")

    # --- Step 1: Encrypt the original zip file ---
    encrypted_file_name = f"{os.path.basename(original_zip_path)}.enc"
    encrypted_file_path = os.path.join(temp_dir, encrypted_file_name)
    secondary_key_file_name = "secondary_key.txt"
    secondary_key_path = os.path.join(temp_dir, secondary_key_file_name)

    # Simulate the external encryptor call.
    # In a real scenario, this would be:
    # subprocess.run(['external_encryptor', '--input', original_zip_path, '--key', primary_key, '--output', encrypted_file_path])
    print(f"Simulating encryption of {original_zip_path} with primary key...")
    try:
        # Create a dummy encrypted file for demonstration
        with open(encrypted_file_path, 'w') as f:
            f.write(f"ENCRYPTED_DATA_FOR_{os.path.basename(original_zip_path)}_WITH_KEY_{primary_key}")
    except Exception as e:
        print(f"Encryption simulation failed: {e}")
        return

    # --- Step 2: Create the secondary key file ---
    try:
        with open(secondary_key_path, 'w') as f:
            f.write(secondary_key)
        print(f"Secondary key saved to {secondary_key_path}")
    except Exception as e:
        print(f"Failed to write secondary key: {e}")
        return

    # --- Step 3: Create the final container zip file ---
    final_zip_name = f"{os.path.basename(original_zip_path)}_secure.zip"
    final_zip_path = os.path.join(temp_dir, final_zip_name)

    # Simulate creating the final zip containing the encrypted file and the key
    # In a real scenario, you would use 'zipfile' module or another external tool here.
    print(f"Simulating creation of final container zip: {final_zip_path}")
    try:
        # Create a dummy final zip file
        with open(final_zip_path, 'w') as f:
            f.write(f"This is the final secure archive containing {encrypted_file_name} and {secondary_key_file_name}")
    except Exception as e:
        print(f"Final zip creation simulation failed: {e}")
        return

    # --- Step 4: Move files to the target directory and clean up ---
    try:
        # Ensure the target directory exists
        os.makedirs(output_dir, exist_ok=True)

        # Copy the final package to the target directory
        shutil.copy(final_zip_path, os.path.join(output_dir, final_zip_name))

        # Clean up the original file
        os.remove(original_zip_path)
        print(f"Successfully removed original file: {original_zip_path}")

        # Clean up the temporary directory contents (optional, but good practice)
        # We keep the temp_dir for a moment to ensure the final copy succeeded,
        # but we clean up the intermediate files.
        os.remove(encrypted_file_path)
        os.remove(secondary_key_path)

        # Remove the temporary directory itself
        shutil.rmtree(temp_dir)
        print(f"Cleaned up temporary directory: {temp_dir}")

        print(f"\n--- SUCCESS ---")
        print(f"Encrypted package created successfully in: {output_dir}")
        print(f"Final file: {final_zip_name}")

    except Exception as e:
        print(f"Error during final file movement or cleanup: {e}")
        # Attempt to clean up temp directory even on failure
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)


if __name__ == '__main__':
    # Setup for demonstration
    ORIGINAL_FILE = "data.zip"
    PRIMARY_KEY = "supersecret_master_key"
    SECONDARY_KEY = "backup_key_123"
    OUTPUT_DIRECTORY = "secure_archives"

    # Create a dummy original file to work with
    with open(ORIGINAL_FILE, 'w') as f:
        f.write("This is the content of the original zip file.")

    # Run the process
    encrypt_and_repackage(ORIGINAL_FILE, PRIMARY_KEY, SECONDARY_KEY, OUTPUT_DIRECTORY)

import zipfile
import os
import hashlib

def create_hashed_zip(file_path, zip_filename):
    """
    Creates a ZIP archive containing a single file with a hashed name.

    Args:
        file_path (str): The path to the file to be added.
        zip_filename (str): The name of the ZIP file to create.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file {file_path} does not exist.")

    # 1. Calculate the hash of the file content (e.g., SHA256)
    hasher = hashlib.sha256()
    try:
        with open(file_path, 'rb') as f:
            buf = f.read()
            hasher.update(buf)
    except IOError as e:
        raise IOError(f"Error reading file {file_path}: {e}")

    file_hash = hasher.hexdigest()
    
    # 2. Define the name inside the ZIP file using the hash
    # We use a simple structure: hash.ext (assuming the original extension is known or irrelevant)
    # For simplicity, we'll just use the hash as the name inside the zip.
    hashed_name_in_zip = f"{file_hash}.dat" 

    # 3. Ensure the directory structure for the zip file exists (though zipfile handles the archive itself)
    # This step is mostly defensive, ensuring the parent directory of the zip file exists.
    zip_dir = os.path.dirname(zip_filename)
    if zip_dir and not os.path.exists(zip_dir):
        os.makedirs(zip_dir, exist_ok=True)

    # 4. Create the ZIP archive
    try:
        with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zf:
            # Add the file to the zip, using the hashed name as the internal name
            zf.write(file_path, hashed_name_in_zip)
        print(f"Successfully created {zip_filename} containing '{hashed_name_in_zip}'")
    except Exception as e:
        print(f"Error creating zip file: {e}")

if __name__ == '__main__':
    # Example usage:
    # 1. Create a dummy file
    dummy_file_name = "test_data.txt"
    with open(dummy_file_name, "w") as f:
        f.write("This is some test content.")

    # 2. Define the output zip name
    output_zip_name = "archives/my_file_archive.zip"

    # 3. Run the function
    create_hashed_zip(dummy_file_name, output_zip_name)

    # Cleanup (optional)
    # os.remove(dummy_file_name)
    # # Clean up the zip file and directory if they are empty
    # os.remove(output_zip_name)
    # os.rmdir("archives")

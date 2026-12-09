import requests
import zipfile
import os
import urllib.parse

def download_and_extract(url, output_dir, zip_filename):
    if os.path.exists(zip_filename):
        print(f"Compressed file '{zip_filename}' already exists. Skipping download.")
        return

    print(f"Downloading {url}...")
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        # Save the file
        with open(zip_filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"Download complete. Saved as {zip_filename}")

    except requests.exceptions.RequestException as e:
        print(f"Error during download: {e}")
        return

    # Check if the extracted files already exist (we check the target directory)
    # This is a heuristic check. A more robust check would involve knowing the exact contents.
    # Here, we check if *any* file exists in the target directory that might be the expected output.
    extracted_files_exist = any(os.path.exists(os.path.join(output_dir, f)) for f in os.listdir(output_dir) if not os.path.isdir(os.path.join(output_dir, f)))
    
    if extracted_files_exist:
        print(f"Files in '{output_dir}' already exist. Skipping extraction.")
        # We still proceed to cleanup the zip file if we decide to keep the zip file for some reason,
        # but based on the prompt, we should stop here if the contents exist.
        return

    print(f"Extracting {zip_filename} to {output_dir}...")
    try:
        with zipfile.ZipFile(zip_filename, 'r') as zip_ref:
            zip_ref.extractall(output_dir)
        print("Extraction complete.")
    except zipfile.BadZipFile:
        print(f"Error: {zip_filename} is not a valid zip file.")
        return
    except Exception as e:
        print(f"Error during extraction: {e}")
        return

    # Remove the compressed file
    try:
        os.remove(zip_filename)
        print(f"Successfully removed {zip_filename}.")
    except OSError as e:
        print(f"Error removing {zip_filename}: {e}")

if __name__ == '__main__':
    # --- Configuration ---
    # Example usage: Replace these with your actual values
    DOWNLOAD_URL = "http://example.com/path/to/your/archive.zip" 
    OUTPUT_DIRECTORY = "extracted_content"
    ZIP_FILENAME = "archive.zip"
    # ---------------------

    # Setup the output directory if it doesn't exist
    os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)

    # Run the main function
    download_and_extract(DOWNLOAD_URL, OUTPUT_DIRECTORY, ZIP_FILENAME)

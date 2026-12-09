import os
import shutil
import tarfile
import zipfile
import urllib.request

def process_products(products_data, build_folder):
    """
    Processes products by downloading, extracting, and staging files.

    Args:
        products_data (dict): Dictionary where keys are product names
                               and values are tuples (package_url, package_type).
        build_folder (str): The root directory where staging and final folders will be created.
    """
    if not os.path.exists(build_folder):
        os.makedirs(build_folder)

    for product_name, (package_url, package_type) in products_data.items():
        staging_folder = os.path.join(build_folder, f"staging_{product_name}")
        final_folder = os.path.join(build_folder, f"final_{product_name}")

        # 1. Create staging folder
        os.makedirs(staging_folder, exist_ok=True)
        print(f"Created staging folder for {product_name}: {staging_folder}")

        # 2. Download and extract package
        temp_download_path = os.path.join(staging_folder, f"{product_name}_package")
        
        try:
            if package_type == 'tar':
                # Download
                print(f"Downloading {product_name} from {package_url}...")
                urllib.request.urlretrieve(package_url, temp_download_path)
                
                # Extract (assuming tar file)
                print(f"Extracting {product_name}...")
                with tarfile.open(temp_download_path, "r") as tar:
                    tar.extractall(staging_folder)
                os.remove(temp_download_path)
            
            elif package_type == 'zip':
                # Download
                print(f"Downloading {product_name} from {package_url}...")
                temp_zip_path = os.path.join(staging_folder, f"{product_name}.zip")
                urllib.request.urlretrieve(package_url, temp_zip_path)
                
                # Extract (assuming zip file)
                import zipfile
                print(f"Extracting {product_name}...")
                with zipfile.ZipFile(temp_zip_path, 'r') as zip_ref:
                    zip_ref.extractall(staging_folder)
                os.remove(temp_zip_path)
            
            else:
                print(f"Unsupported package type for {product_name}: {package_type}")
                continue

        except Exception as e:
            print(f"Error processing {product_name}: {e}")
            continue

        # 3. Move extracted files to final folder
        os.makedirs(final_folder, exist_ok=True)
        print(f"Moving files from staging to final folder: {final_folder}")
        
        for item in os.listdir(staging_folder):
            s = os.path.join(staging_folder, item)
            d = os.path.join(final_folder, item)
            if os.path.isdir(s):
                # Move directory contents recursively
                shutil.move(s, final_folder)
            else:
                # Move file
                shutil.move(s, final_folder)
        
        # Clean up staging folder (optional, but good practice)
        shutil.rmtree(staging_folder)
        print(f"Staging folder cleaned up for {product_name}.")

        # 4. Create zip file of the final folder
        zip_filename = f"{product_name}_final_build.zip"
        zip_path = os.path.join(build_folder, zip_filename)
        
        print(f"Creating zip archive: {zip_path}")
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(final_folder):
                for file in files:
                    file_path = os.path.join(root, file)
                    # Create archive path relative to the final_folder
                    arcname = os.path.relpath(file_path, final_folder)
                    zipf.write(file_path, arcname)
        
        print(f"Successfully created {zip_filename} for {product_name}.")


if __name__ == '__main__':
    # --- Example Usage ---
    # NOTE: For this code to run successfully, the URLs must point to actual files.
    # We use placeholder URLs here.
    
    # Example data structure: {product_name: (package_url, package_type)}
    # package_type can be 'tar' or 'zip'
    products = {
        "WidgetA": ("http://example.com/widget_a.tar.gz", "tar"),
        "GadgetB": ("http://example.com/gadget_b.zip", "zip")
    }
    
    output_directory = "build_output"
    
    # Create dummy files/folders in the build_output directory for testing the structure
    # (This part is complex to mock perfectly without external files, so the main function relies on the logic)
    
    print("--- Starting Product Build Process ---")
    process_products(products, output_directory)
    print("--- Process Complete ---")

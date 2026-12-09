def read_version_and_populate_metadata(file_path, metadata_dict):
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return metadata_dict

    # Assuming the version number is on a specific line, e.g., the 3rd line (index 2)
    # and it follows a pattern like "Version: X.Y.Z"
    target_line_index = 2
    if len(lines) > target_line_index:
        line = lines[target_line_index].strip()
        
        # Simple extraction logic: look for "Version: " and take what follows
        if line.startswith("Version:"):
            version_string = line.split("Version:")[1].strip()
            metadata_dict['version'] = version_string
        else:
            print(f"Warning: Line {target_line_index + 1} does not start with 'Version:'.")
            metadata_dict['version'] = "unknown"
    else:
        print("Error: File does not have enough lines to find the version.")
        metadata_dict['version'] = "unknown"
        
    # Add other placeholder metadata if needed
    metadata_dict['source_file'] = file_path
    
    return metadata_dict

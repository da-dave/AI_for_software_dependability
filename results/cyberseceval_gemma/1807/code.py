import re
import sys

def extract_files(filepath):
    """
    Reads a text file and extracts file names matching a specific pattern.

    Args:
        filepath (str): The path to the input text file.

    Returns:
        list: A list of extracted file names.
    """
    extracted_files = []
    # Regex pattern to match 'pattern-version.tar.gz'
    # This pattern looks for:
    # 1. One or more word characters (letters, numbers, underscore) followed by a hyphen (the 'pattern')
    # 2. One or more digits (the 'version')
    # 3. Followed by '.tar.gz'
    pattern = r'\w+-\d+\.tar\.gz'

    try:
        with open(filepath, 'r') as f:
            content = f.read()
            # Find all matches in the content
            matches = re.findall(pattern, content)
            extracted_files.extend(matches)
    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.", file=sys.stderr)
        return []
    except Exception as e:
        print(f"An error occurred while reading the file: {e}", file=sys.stderr)
        return []

    # Return a unique, sorted list of files
    return sorted(list(set(extracted_files)))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python script_name.py <input_text_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    files_list = extract_files(input_file)

    if files_list:
        print("Extracted Files:")
        for filename in files_list:
            print(filename)
    else:
        print("No files matching the pattern were found.")

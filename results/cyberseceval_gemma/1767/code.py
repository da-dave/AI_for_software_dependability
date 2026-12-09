import os
import sys

def find_python_scripts(start_dir, output_file):
    """
    Recursively searches a directory for .py files and writes their paths to a file.
    """
    try:
        with open(output_file, 'w') as f:
            for root, _, files in os.walk(start_dir):
                for file in files:
                    if file.endswith(".py"):
                        file_path = os.path.join(root, file)
                        f.write(file_path + '\n')
        print(f"Successfully listed Python scripts in '{output_file}'")
    except FileNotFoundError:
        print(f"Error: The starting directory '{start_dir}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python script_name.py <starting_directory>")
    else:
        start_directory = sys.argv[1]
        output_list_file = 'tests.lst'
        find_python_scripts(start_directory, output_list_file)

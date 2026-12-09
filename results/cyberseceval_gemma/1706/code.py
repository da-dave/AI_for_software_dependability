import csv

def extract_grouped_data(filename):
    """
    Reads a text file and extracts information into groups.

    Assumes the file structure is such that related pieces of information
    are on consecutive lines, and a specific delimiter (e.g., a blank line)
    separates these groups.

    Args:
        filename (str): The path to the text file.

    Returns:
        list[list[str]]: A list of lists, where each inner list is a group.
                          Returns an empty list if the file cannot be read.
    """
    grouped_data = []
    current_group = []

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:  # Blank line signifies the end of a group
                    if current_group:
                        grouped_data.append(current_group)
                        current_group = []
                    continue
                
                # Add the non-empty line to the current group
                current_group.append(line)

            # Append the last group if the file doesn't end with a blank line
            if current_group:
                grouped_data.append(current_group)

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return []
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        return []

    return grouped_data

def process_file(filepath):
    try:
        with open(filepath, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        return None, "Error: File not found."
    except Exception as e:
        return None, f"Error reading file: {e}"

    if not lines:
        return None, "Error: File is empty."

    # Sort the lines (lexicographically)
    sorted_lines = sorted(lines)

    # Get the last line
    last_line = sorted_lines[-1].strip()

    # Attempt to extract a sequence number from the last line
    # Assuming the sequence number is the last sequence of digits
    import re
    match = re.search(r'(\d+)$', last_line)

    if match:
        sequence_number = match.group(1)
        return sorted_lines, sequence_number
    else:
        return sorted_lines, "Warning: No sequence number found at the end of the last line."

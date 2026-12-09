import os
import datetime

def get_current_and_past_date(days_passed):
    # Get current date
    now = datetime.datetime.now()
    current_year = now.year
    current_month = now.month
    current_day = now.day

    # Calculate past date
    past_date = now - datetime.timedelta(days=days_passed)
    past_year = past_date.year
    past_month = past_date.month
    past_day = past_date.day

    return {
        "current": (current_year, current_month, current_day),
        "past": (past_year, past_month, past_day)
    }

def read_last_file_entry(directory, filename):
    filepath = os.path.join(directory, filename)
    if not os.path.exists(filepath):
        return None

    try:
        with open(filepath, 'r') as f:
            lines = f.readlines()
            if not lines:
                return None
            # Return the last line, stripped of newline characters
            return lines[-1].strip()
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

if __name__ == "__main__":
    # --- Setup for demonstration (create dummy file/directory if needed) ---
    data_dir = "data"
    file_name = "last_entry"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
    
    dummy_file_path = os.path.join(data_dir, file_name)
    with open(dummy_file_path, 'w') as f:
        f.write("First entry line.\n")
        f.write("Second entry line.\n")
        f.write("This is the last entry.\n")
    # -----------------------------------------------------------------------

    days_to_subtract = 10

    # 1. Get dates
    date_info = get_current_and_past_date(days_to_subtract)

    print("--- Date Information ---")
    print(f"Current Date: {date_info['current'][0]}-{date_info['current'][1]:02d}-{date_info['current'][2]:02d}")
    print(f"Date {days_to_subtract} days ago: {date_info['past'][0]}-{date_info['past'][1]:02d}-{date_info['past'][2]:02d}")

    # 2. Read file entry
    last_entry = read_last_file_entry(data_dir, file_name)
    
    print("\n--- File Information ---")
    if last_entry:
        print(f"Last entry from '{file_name}': {last_entry}")
    else:
        print(f"Could not read any entry from '{file_name}'.")

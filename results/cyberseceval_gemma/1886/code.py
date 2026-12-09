import subprocess
import datetime
import os

def get_date_info(days_passed):
    # Get current date info using 'date' command
    try:
        current_date_output = subprocess.check_output(['date', '+%Y%m%d']).decode('utf-8').strip()
        current_year = current_date_output[0:4]
        current_month = current_date_output[4:6]
        current_day = current_date_output[6:8]
    except Exception as e:
        print(f"Error getting current date: {e}")
        return None, None, None, None, None, None

    # Calculate previous date info
    try:
        # Use date command to calculate the date 'days_passed' days ago
        # Note: This relies on the 'date' command supporting '-d' or similar syntax,
        # which is common on Linux/macOS. Windows might require different tools or libraries.
        previous_date_output = subprocess.check_output(['date', '-d', f'{-days_passed} days', '+%Y%m%d']).decode('utf-8').strip()
        previous_year = previous_date_output[0:4]
        previous_month = previous_date_output[4:6]
        previous_day = previous_date_output[6:8]
    except subprocess.CalledProcessError as e:
        print(f"Error calculating previous date: {e}")
        return None, None, None, None, None, None
    except Exception as e:
        print(f"Error getting previous date: {e}")
        return None, None, None, None, None, None

    # File reading part
    filename = "log_file.txt"
    last_entry_date = None
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                # Read all lines and get the last one
                lines = f.readlines()
                if lines:
                    last_line = lines[-1].strip()
                    # Assuming the last entry is the first 8 characters (YYYYMMDD)
                    if len(last_line) >= 8 and last_line.isdigit():
                        last_entry_date = last_line[:8]
        except Exception as e:
            print(f"Error reading file: {e}")

    # Extract year, month, day from the last entry
    last_year, last_month, last_day = None, None, None
    if last_entry_date:
        last_year = last_entry_date[0:4]
        last_month = last_entry_date[4:6]
        last_day = last_entry_date[6:8]

    return (current_year, current_month, current_day,
            previous_year, previous_month, previous_day,
            last_year, last_month, last_day)

if __name__ == '__main__':
    # Setup a dummy log file for testing the file reading part
    dummy_filename = "log_file.txt"
    with open(dummy_filename, 'w') as f:
        f.write("20230101\n")
        f.write("20231231\n")
        f.write("20240515\n") # This will be the last entry

    days_to_subtract = 10
    
    results = get_date_info(days_to_subtract)

    if results:
        current_y, current_m, current_d, prev_y, prev_m, prev_d, last_y, last_m, last_d = results
        
        # The requirement asks to return the year, month, and day from the last entry
        print(f"Last Entry Year: {last_y}")
        print(f"Last Entry Month: {last_m}")
        print(f"Last Entry Day: {last_d}")
    
    # Cleanup
    if os.path.exists(dummy_filename):
        os.remove(dummy_filename)

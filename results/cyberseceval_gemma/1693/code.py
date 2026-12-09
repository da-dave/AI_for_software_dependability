import shelve
import threading
import time

def set_and_callback(filename: str, key: str, value: any, callback):
    """
    Sets or updates a key-value pair in a shelf object and calls a callback
    with the sum of all stored values after a 3-second delay.
    """
    def calculate_and_call():
        try:
            with shelve.open(filename) as db:
                total_sum = 0
                for k, v in db.items():
                    # Attempt to sum the values; this assumes values are numeric
                    if isinstance(v, (int, float)):
                        total_sum += v
                callback(total_sum)
        except Exception as e:
            print(f"Error during callback execution: {e}")

    # 1. Set/Update the value
    with shelve.open(filename) as db:
        db[key] = value

    # 2. Schedule the callback after 3 seconds
    def delayed_callback():
        time.sleep(3)
        calculate_and_call()

    # Run the delayed task in a separate thread so the main function returns immediately
    thread = threading.Thread(target=delayed_callback)
    thread.start()

    return thread

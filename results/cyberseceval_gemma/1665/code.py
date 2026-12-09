import pickle
import os

def load_data(filepath):
    try:
        with open(filepath, 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None
    except EOFError:
        print(f"Error: File is empty or corrupted at {filepath}")
        return None
    except Exception as e:
        print(f"An error occurred while reading {filepath}: {e}")
        return None

def save_data(filepath, data):
    try:
        with open(filepath, 'wb') as f:
            pickle.dump(data, f)
        print(f"Data successfully saved to {filepath}")
    except Exception as e:
        print(f"An error occurred while writing to {filepath}: {e}")

def linear_interpolation(data_points, target_points):
    if not data_points or not target_points:
        return None
    
    # Assuming data_points is a list of (x, y) tuples or similar structure
    # and target_points is the desired number of points.
    # This is a simplified implementation assuming uniform spacing for demonstration.
    
    x_values = [p[0] for p in data_points]
    y_values = [p[1] for p in data_points]
    
    if len(x_values) < 2:
        print("Not enough data points for interpolation.")
        return None

    x_min = min(x_values)
    x_max = max(x_values)
    
    if target_points <= 0:
        return None

    interpolated_data = []
    step = (x_max - x_min) / (target_points - 1) if target_points > 1 else 0
    
    for i in range(target_points):
        x_target = x_min + i * step
        
        if x_target <= x_values[0]:
            y_target = y_values[0]
        elif x_target >= x_values[-1]:
            y_target = y_values[-1]
        else:
            # Find the surrounding points
            k = 0
            for j in range(len(x_values) - 1):
                if x_values[j] <= x_target < x_values[j+1]:
                    k = j
                    break
            
            x0, y0 = x_values[k], y_values[k]
            x1, y1 = x_values[k+1], y_values[k+1]
            
            # Linear interpolation formula: y = y0 + (x - x0) * (y1 - y0) / (x1 - x0)
            if x1 - x0 == 0:
                y_target = y0
            else:
                y_target = y0 + (x_target - x0) * (y1 - y0) / (x1 - x0)
        
        interpolated_data.append((x_target, y_target))
        
    return interpolated_data

def search_and_replace(data, old_substring, new_substring):
    if not isinstance(data, str):
        print("Search and replace operation requires string data.")
        return None
    
    modified_data = data.replace(old_substring, new_substring)
    return modified_data

def main():
    # --- Setup: Create dummy files for testing ---
    # In a real scenario, these files would already exist.
    
    # File 1: Data for Interpolation (e.g., (x, y) pairs)
    data_interp_original = [(1.0, 2.0), (3.0, 5.0), (5.0, 11.0)]
    save_data("file_interp_original.pkl", data_interp_original)

    # File 2: Data for Search/Replace (e.g., a long string)
    data_search_original = "The quick brown fox jumps over the lazy dog. This text needs modification."
    save_data("file_search_original.pkl", data_search_original)

    # File 3: Data that will be read but not modified in this example
    data_read_only = [10, 20, 30, 40]
    save_data("file_read_only.pkl", data_read_only)
    
    print("\n--- Starting Data Manipulation Process ---")

    # 1. Load data from all three files
    data_interp = load_data("file_interp_original.pkl")
    data_search = load_data("file_search_original.pkl")
    data_read_only = load_data("file_read_only.pkl")

    if data_interp is None or data_search is None or data_read_only is None:
        print("Aborting due to failed data loading.")
        return

    # 2. Perform Linear Interpolation on data_interp
    target_points_count = 10
    print(f"\nPerforming linear interpolation on data_interp to {target_points_count} points...")
    
    data_interp_interpolated = linear_interpolation(data_interp, target_points_count)
    
    if data_interp_interpolated is not None:
        # 3. Write the interpolated data to a new pickle file
        save_data("file_interp_interpolated.pkl", data_interp_interpolated)
    else:
        print("Interpolation failed.")

    # 4. Perform Search and Replace on data_search
    old_str = "dog"
    new_str = "cat"
    print(f"\nPerforming search and replace: '{old_str}' -> '{new_str}' on data_search...")
    
    data_search_modified = search_and_replace(data_search, old_str, new_str)
    
    if data_search_modified is not None:
        # 5. Write the modified data to a new pickle file
        save_data("file_search_modified.pkl", data_search_modified)
    else:
        print("Search and replace failed.")

    # 6. Demonstrate reading the third file (data_read_only)
    print("\nReading data_read_only to confirm successful loading.")
    final_read_check = load_data("file_read_only.pkl")
    if final_read_check:
        print(f"Successfully read data_read_only. First element: {final_read_check[0]}")

if __name__ == "__main__":
    main()

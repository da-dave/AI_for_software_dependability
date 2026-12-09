import numpy as np
import random

def extract_features_and_labels(file_path: str, num_samples: int, feature_range: tuple, num_classes: int) -> tuple[np.ndarray, np.ndarray]:
    """
    Reads a binary file, extracts a specified number of features using random sampling,
    and returns the input data and one-hot encoded classification labels.

    Args:
        file_path: The path to the binary file.
        num_samples: The number of samples to extract.
        feature_range: A tuple (start_byte, end_byte) defining the byte range
                       where features are expected.
        num_classes: The total number of possible classes.

    Returns:
        A tuple containing (input_data_array, one_hot_labels_array).
    """
    try:
        with open(file_path, 'rb') as f:
            file_size = f.seek(0, 2)
            f.seek(0)
            
            # Determine the maximum number of potential samples based on the range
            # Assuming each sample occupies a fixed block size for simplicity in this context,
            # or we sample based on byte positions. Here, we sample byte positions.
            
            start_byte, end_byte = feature_range
            
            if start_byte >= end_byte:
                raise ValueError("Invalid feature range.")

            # Generate random sample positions within the range
            if num_samples > (end_byte - start_byte):
                raise ValueError("Requested number of samples exceeds the available byte range.")
                
            sample_byte_positions = sorted(random.sample(range(start_byte, end_byte), num_samples))

            input_data = []
            labels = []

            for byte_pos in sample_byte_positions:
                f.seek(byte_pos)
                # Read a fixed block size (e.g., 4 bytes for a feature vector)
                # In a real scenario, the feature size would be defined.
                # Here, we read 4 bytes and treat them as a single feature value for demonstration.
                try:
                    raw_feature_bytes = f.read(4)
                    if len(raw_feature_bytes) < 4:
                        # Stop if we hit EOF unexpectedly
                        break
                    
                    # Convert bytes to an integer (assuming little-endian for simplicity)
                    feature_value = int.from_bytes(raw_feature_bytes, byteorder='little')
                    
                    # Simulate feature extraction: we treat the integer as the feature value
                    input_data.append(feature_value)
                    
                    # Simulate label extraction: assume the next 4 bytes hold the class ID
                    next_byte_pos = f.tell()
                    if next_byte_pos + 4 <= file_size:
                        next_raw_label_bytes = f.read(4)
                        class_id = int.from_bytes(next_raw_label_bytes, byteorder='little')
                        
                        # One-hot encoding
                        one_hot = np.zeros(num_classes, dtype=np.uint8)
                        if 0 <= class_id < num_classes:
                            one_hot[class_id] = 1
                        labels.append(one_hot)
                        
                    else:
                        # Not enough bytes left for a label
                        break

                except Exception as e:
                    print(f"Error reading file at position {byte_pos}: {e}")
                    break

        # Convert lists to numpy arrays
        input_data_array = np.array(input_data, dtype=np.uint32).reshape(-1, 1)
        labels_array = np.array(labels, dtype=np.uint8)
        
        return input_data_array, labels_array

    except FileNotFoundError:
        raise FileNotFoundError(f"The file was not found at {file_path}")
    except ValueError as e:
        raise e
    except Exception as e:
        raise RuntimeError(f"An unexpected error occurred: {e}")

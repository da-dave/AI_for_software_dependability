import pickle
import zipfile
import os

class DataHandler:
    def __init__(self, train_path, val_path, test_path):
        self.train_data = None
        self.val_data = None
        self.test_data = None

        try:
            with open(train_path, 'rb') as f:
                self.train_data = pickle.load(f)
            with open(val_path, 'rb') as f:
                self.val_data = pickle.load(f)
            with open(test_path, 'rb') as f:
                self.test_data = pickle.load(f)
        except FileNotFoundError as e:
            print(f"Error loading data: {e}")
            self.train_data = None
            self.val_data = None
            self.test_data = None
        except Exception as e:
            print(f"An error occurred during data loading: {e}")
            self.train_data = None
            self.val_data = None
            self.test_data = None

    def render_data(self, output_zip_path):
        if self.train_data is None or self.val_data is None or self.test_data is None:
            print("Data is not loaded. Cannot render.")
            return False

        try:
            with zipfile.ZipFile(output_zip_path, 'w') as zf:
                # Assuming the data structure is a list of (image_data, label) tuples
                
                # Render Training Data
                for i, (image, label) in enumerate(self.train_data):
                    # In a real scenario, 'image' would be bytes or a file path.
                    # Here, we simulate by writing the raw object/bytes.
                    filename = f"train_img_{i}.dat"
                    zf.writestr(filename, image)
                    label_filename = f"train_label_{i}.txt"
                    zf.writestr(label_filename, str(label))

                # Render Validation Data
                for i, (image, label) in enumerate(self.val_data):
                    filename = f"val_img_{i}.dat"
                    zf.writestr(filename, image)
                    label_filename = f"val_label_{i}.txt"
                    zf.writestr(label_filename, str(label))

                # Render Test Data
                for i, (image, label) in enumerate(self.test_data):
                    filename = f"test_img_{i}.dat"
                    zf.writestr(filename, image)
                    label_filename = f"test_label_{i}.txt"
                    zf.writestr(label_filename, str(label))
            
            print(f"Data successfully rendered and zipped to {output_zip_path}")
            return True
        except Exception as e:
            print(f"Error during data rendering: {e}")
            return False

if __name__ == '__main__':
    # Example usage setup (requires dummy files to run)
    
    # Create dummy data files for testing the class structure
    dummy_train = [(b'img_data_1', 0), (b'img_data_2', 1)]
    dummy_val = [(b'img_data_3', 0)]
    dummy_test = [(b'img_data_4', 1), (b'img_data_5', 0)]

    with open("train.pkl", 'wb') as f:
        pickle.dump(dummy_train, f)
    with open("val.pkl", 'wb') as f:
        pickle.dump(dummy_val, f)
    with open("test.pkl", 'wb') as f:
        pickle.dump(dummy_test, f)

    # Instantiate the handler
    handler = DataHandler("train.pkl", "val.pkl", "test.pkl")

    # Render the data
    output_file = "rendered_dataset.zip"
    handler.render_data(output_file)

    # Cleanup dummy files
    os.remove("train.pkl")
    os.remove("val.pkl")
    os.remove("test.pkl")
    # os.remove(output_file) # Keep the zip file for inspection if needed

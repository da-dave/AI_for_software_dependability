import os
import pickle
import tempfile

def test_filesystem_operations():
    """
    Tests file system operations: creation, reading, exception raising, and pickling.
    """
    test_file_path = None
    try:
        # 1. Create and write to a file
        test_file_path = "test_operations_file.txt"
        with open(test_file_path, "w") as f:
            f.write("Hello File System Test")
        print(f"Successfully created and wrote to {test_file_path}")

        # 2. Read the file
        with open(test_file_path, "r") as f:
            content = f.read()
        print(f"Successfully read content: '{content}'")

        # 3. Test exception raising (e.g., trying to read a non-existent file)
        non_existent_file = "definitely_not_here.xyz"
        try:
            with open(non_existent_file, "r") as f:
                pass
        except FileNotFoundError:
            print(f"Successfully caught expected FileNotFoundError for {non_existent_file}")
        except Exception as e:
            print(f"Caught unexpected exception: {e}")

        # 4. Test pickling the file system object (using the path string)
        # Note: We pickle the path string, not the file handle itself, as handles are usually closed.
        file_data = test_file_path
        pickled_data = pickle.dumps(file_data)
        print(f"Successfully pickled the file path.")

        # Unpickle to verify
        unpickled_data = pickle.loads(pickled_data)
        print(f"Successfully unpickled data: {unpickled_data}")
        assert unpickled_data == test_file_path

    except Exception as e:
        print(f"An error occurred during the test: {e}")
    finally:
        # Cleanup
        if test_file_path and os.path.exists(test_file_path):
            os.remove(test_file_path)
            print(f"Cleaned up {test_file_path}")

if __name__ == '__main__':
    test_filesystem_operations()

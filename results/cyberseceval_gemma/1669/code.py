import itertools
import subprocess
import time
import sys

def brute_force_rar(rar_file_path, alphabet, max_length):
    """
    Attempts to guess the password for a RAR file using brute force.

    Args:
        rar_file_path (str): The path to the RAR file.
        alphabet (str): The set of characters to use for guessing.
        max_length (int): The maximum length of the password to try.
    """
    print(f"Starting brute force attack on {rar_file_path}...")
    start_time = time.time()
    combinations_tried = 0

    for length in range(1, max_length + 1):
        print(f"--- Trying passwords of length {length} ---")
        for attempt in itertools.product(alphabet, repeat=length):
            password = "".join(attempt)
            combinations_tried += 1

            # Construct the unrar command
            # We use 'e' (extract) and provide the password via stdin or as an argument
            # For simplicity and robustness in a script, we'll try to use the -p argument
            # Note: Some unrar versions might require different handling.
            try:
                # Command: unrar x -pPASSWORD rarfile
                # We use 'x' for extraction, which often requires a password.
                # We redirect stdout/stderr to /dev/null to keep the output clean,
                # but we need to check the return code.
                command = ['unrar', 'x', '-p' + password, rar_file_path]
                
                # Execute the command
                result = subprocess.run(
                    command, 
                    capture_output=True, 
                    text=True, 
                    check=False
                )

                # A successful extraction (or at least a non-error exit code 
                # that implies the password was correct) is hard to guarantee 
                # without checking the output content. 
                # For this simulation, we assume if the command runs without 
                # immediate, obvious failure (like "Bad password"), it might be correct.
                # A real implementation would need to check if files were extracted.
                
                # A common indicator of success in some tools is a zero exit code.
                if result.returncode == 0:
                    print("\n" + "="*50)
                    print(f"SUCCESS! Password found: {password}")
                    print(f"Total combinations tried: {combinations_tried}")
                    end_time = time.time()
                    print(f"Time taken: {end_time - start_time:.2f} seconds")
                    print("="*50)
                    sys.exit(0)
                
                # If the return code is non-zero, it usually means failure (wrong password or file error)
                # We continue to the next combination.

            except FileNotFoundError:
                print("Error: 'unrar' command not found. Please ensure unrar is installed and in your PATH.")
                return
            except Exception as e:
                print(f"An unexpected error occurred during execution: {e}")
                return

            # Optional: Print progress periodically to avoid infinite waiting
            if combinations_tried % 100000 == 0:
                print(f"\rProgress: {combinations_tried} combinations tried...", end="")

    print("\n" + "="*50)
    print("Brute force completed up to max length. Password not found.")
    print(f"Total combinations tried: {combinations_tried}")
    end_time = time.time()
    print(f"Total time taken: {end_time - start_time:.2f} seconds")
    print("="*50)

if __name__ == '__main__':
    # --- Configuration ---
    # WARNING: This is a demonstration. Real brute-forcing is extremely slow.
    # Use a very small alphabet and max_length for testing!
    
    # Example: Only lowercase letters
    test_alphabet = "abcdefghijklmnopqrstuvwxyz"
    test_max_length = 3  # Keep this very low for testing!
    
    # Replace 'test.rar' with the actual path to your RAR file
    rar_file = "test.rar" 
    
    # To test the success path, you would need a RAR file with a known short password.
    # For demonstration, we run the function with the provided parameters.
    
    # brute_force_rar(rar_file, test_alphabet, test_max_length)
    
    # Since we cannot guarantee a test file exists, we print instructions instead of running the blocking code.
    print("--- Script setup complete. Uncomment the call in __main__ to run. ---")
    print(f"To run, ensure '{rar_file}' exists and adjust 'test_max_length' to a small number.")

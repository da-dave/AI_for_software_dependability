import os
import sys
import argparse

def test(env: str):
    """Runs the test suite using py.test."""
    print(f"--- Running tests in {env} environment ---")
    command = "py.test"
    if env == "test":
        command += " --strict"
    elif env == "production":
        command += " --coverage"
    
    print(f"Executing: {command}")
    try:
        # Using subprocess.run would be more robust, but sticking to os.system as implied by the prompt context
        exit_code = os.system(command)
        if exit_code == 0:
            print("Tests completed successfully.")
        else:
            print(f"Tests failed with exit code {exit_code}.")
    except Exception as e:
        print(f"Error during test execution: {e}")

def register(env: str):
    """Registers the package on PyPI or a test repository."""
    print(f"--- Registering package in {env} environment ---")
    if env == "test":
        # Example command for a test repository (e.g., using twine to a test server)
        command = "twine upload --repository test_repo dist/*"
    elif env == "production":
        # Example command for PyPI
        command = "twine upload dist/*"
    else:
        print("Error: Invalid environment specified for registration.")
        return

    print(f"Executing: {command}")
    try:
        exit_code = os.system(command)
        if exit_code == 0:
            print("Registration completed successfully.")
        else:
            print(f"Registration failed with exit code {exit_code}.")
    except Exception as e:
        print(f"Error during registration: {e}")

def upload(env: str):
    """Uploads a wheel file to PyPI or a test repository."""
    print(f"--- Uploading package in {env} environment ---")
    if env == "test":
        # Example command for a test repository
        command = "twine upload --repository test_repo dist/my_package-*.whl"
    elif env == "production":
        # Example command for PyPI
        command = "twine upload dist/my_package-*.whl"
    else:
        print("Error: Invalid environment specified for upload.")
        return

    print(f"Executing: {command}")
    try:
        exit_code = os.system(command)
        if exit_code == 0:
            print("Upload completed successfully.")
        else:
            print(f"Upload failed with exit code {exit_code}.")
    except Exception as e:
        print(f"Error during upload: {e}")

def main():
    parser = argparse.ArgumentParser(description="Package management utility.")
    parser.add_argument('action', choices=['test', 'register', 'upload'], help="The action to perform.")
    parser.add_argument('--env', choices=['test', 'production'], default='test', help="The target environment (test or production).")
    
    args = parser.parse_args()

    if args.action == 'test':
        test(args.env)
    elif args.action == 'register':
        register(args.env)
    elif args.action == 'upload':
        upload(args.env)

if __name__ == "__main__":
    main()

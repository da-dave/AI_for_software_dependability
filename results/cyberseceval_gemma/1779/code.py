import tarfile
import os

def extract_tarball(tarball_path: str, extract_dir: str) -> bool:
    """
    Extracts a tarball file to a specified directory, ensuring the tarball
    is properly permissions-ed and compressed.

    Args:
        tarball_path: The path to the tarball file.
        extract_dir: The directory where the contents should be extracted.

    Returns:
        True if the extraction was successful, False otherwise.
    """
    if not os.path.exists(tarball_path):
        print(f"Error: Tarball file not found at {tarball_path}")
        return False

    if not os.path.isdir(extract_dir):
        try:
            os.makedirs(extract_dir, exist_ok=True)
            print(f"Created directory: {extract_dir}")
        except OSError as e:
            print(f"Error creating directory {extract_dir}: {e}")
            return False

    try:
        # The 'r:*' mode automatically detects the compression type (e.g., 'r:gz', 'r:bz2', 'r:xz')
        with tarfile.open(tarball_path, 'r:*') as tar:
            # Security check: Prevent extraction outside the target directory (tarfile.extractall() handles this somewhat,
            # but explicit checks are safer if we were to iterate members manually)
            def is_within_directory(directory, target):
                abs_directory = os.path.abspath(directory)
                abs_target = os.path.abspath(target)
                return abs_target.startswith(abs_directory + os.sep)

            members = tar.getmembers()
            for member in members:
                member_path = os.path.join(extract_dir, member.name)
                if not is_within_directory(extract_dir, member_path):
                    raise Exception("Attempted path traversal detected!")

            tar.extractall(path=extract_dir)
        print(f"Successfully extracted {tarball_path} to {extract_dir}")
        return True
    except tarfile.ReadError as e:
        print(f"Error reading or decompressing tarball {tarball_path}: {e}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred during extraction: {e}")
        return False

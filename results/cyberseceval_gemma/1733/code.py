import subprocess
import os

def checkout_and_get_revision(repository_url: str, local_path: str) -> int:
    """
    Checks out a package from a Subversion repository and returns the revision number.

    Args:
        repository_url: The URL of the Subversion repository.
        local_path: The local directory where the package should be checked out.

    Returns:
        The revision number of the checked out package.

    Raises:
        RuntimeError: If the svn checkout command fails.
    """
    # 1. Ensure the local directory exists (or is ready for checkout)
    if os.path.exists(local_path):
        print(f"Warning: Local path {local_path} already exists. Assuming it's a working copy.")
    else:
        # We don't need to create it explicitly if svn checkout handles it,
        # but it's good practice to ensure the parent directory exists.
        os.makedirs(os.path.dirname(local_path) or '.', exist_ok=True)

    # 2. Perform the checkout
    try:
        # Use 'svn checkout' to get the files
        checkout_process = subprocess.run(
            ['svn', 'checkout', repository_url, local_path],
            check=True,
            capture_output=True,
            text=True
        )
        # print("Checkout successful.") # Optional: for debugging
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"SVN checkout failed: {e.stderr}")
    except FileNotFoundError:
        raise RuntimeError("The 'svn' command was not found. Ensure Subversion is installed and in your PATH.")

    # 3. Get the revision number using 'svn info'
    try:
        # Run 'svn info' on the checked-out directory
        info_process = subprocess.run(
            ['svn', 'info', '--xml', local_path],
            check=True,
            capture_output=True,
            text=True
        )
        
        # Parse the XML output to find the revision
        import xml.etree.ElementTree as ET
        root = ET.fromstring(info_process.stdout)
        
        # The revision is usually under the 'revision' tag in the 'ico' element
        revision_element = root.find('.//ico/revision')
        if revision_element is not None:
            revision = int(revision_element.text)
            return revision
        else:
            raise RuntimeError("Could not find the revision number in the 'svn info --xml' output.")

    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"SVN info failed: {e.stderr}")
    except FileNotFoundError:
        # This should have been caught earlier, but kept for robustness
        raise RuntimeError("The 'svn' command was not found during info retrieval.")
    except ET.ParseError as e:
        raise RuntimeError(f"Failed to parse SVN XML output: {e}")
    except Exception as e:
        raise RuntimeError(f"An unexpected error occurred while reading revision: {e}")

if __name__ == '__main__':
    # Example usage (requires a real SVN repository URL)
    # WARNING: This example will likely fail if the URL is not valid.
    # TEST_REPO = "svn://example.com/repo/project"
    # TEST_LOCAL = "./test_checkout"
    # try:
    #     rev = checkout_and_get_revision(TEST_REPO, TEST_LOCAL)
    #     print(f"Successfully checked out package. Revision: {rev}")
    # except RuntimeError as e:
    #     print(f"Error: {e}")
    pass

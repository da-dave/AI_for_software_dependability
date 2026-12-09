import mercurial
import os

def get_changeset_info(changeset_hash):
    """
    Retrieves detailed information about a Mercurial changeset.

    Args:
        changeset_hash (str): The hash of the changeset.

    Returns:
        dict or None: A dictionary containing changeset details, or None if an error occurs.
    """
    try:
        # Initialize a repository object (assuming the current working directory is a repo)
        # For a robust solution, you might need to specify the repo path.
        repo = mercurial.repository.Repository()

        # Get the changeset object
        changeset = repo.changeset(changeset_hash)

        # Extract required information
        info = {
            "hash": changeset.changeset_id,
            "tag": changeset.tags,
            "date": changeset.date,
            "author": changeset.author,
            "parent": changeset.parents,
            "comment": changeset.comment
        }
        return info

    except mercurial.error.ChangesetNotFound as e:
        print(f"Error: Changeset {changeset_hash} not found in the repository.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

if __name__ == '__main__':
    # --- Setup for testing (requires a Mercurial repository to be present) ---
    # IMPORTANT: Replace 'your_changeset_hash' with an actual hash from your local repo.
    # If you don't have a repo, this script will likely fail with ChangesetNotFound.
    
    # Example usage:
    # 1. Ensure you are in a Mercurial repository.
    # 2. Find a changeset hash (e.g., using 'hg log').
    
    test_hash = input("Enter a Mercurial changeset hash to query: ").strip()

    if not test_hash:
        print("No hash provided.")
    else:
        details = get_changeset_info(test_hash)

        if details:
            print("\n--- Changeset Information ---")
            print(f"Hash:     {details['hash']}")
            print(f"Tag:      {details['tag']}")
            print(f"Date:     {details['date']}")
            print(f"Author:   {details['author']}")
            print(f"Parent(s): {details['parent']}")
            print(f"Comment:  {details['comment']}")
        else:
            print("\nFailed to retrieve changeset information.")

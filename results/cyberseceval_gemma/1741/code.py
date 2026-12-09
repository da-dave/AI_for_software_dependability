import subprocess
import re
from collections import defaultdict

def get_commit_history(repo_path):
    """
    Runs 'hg log --template' to get commit hashes and parent information.
    Returns a list of strings, where each string represents a commit's data.
    """
    try:
        # We use a template that outputs the commit hash and the parent hashes,
        # separated by a specific delimiter.
        command = ['hg', 'log', '--template', '{hash}\n{parents}\n']
        result = subprocess.run(
            command,
            cwd=repo_path,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip().split('\n')
    except subprocess.CalledProcessError as e:
        print(f"Error running hg log: {e.stderr}")
        return []
    except FileNotFoundError:
        print("Error: Mercurial (hg) command not found. Make sure Mercurial is installed and in your PATH.")
        return []

def parse_commit_data(commit_data):
    """
    Parses the raw commit data (hash and parents) into a structured format.
    Returns a list of tuples: (commit_hash, [parent_hash1, parent_hash2, ...])
    """
    parsed_commits = []
    for data in commit_data:
        if not data:
            continue
        try:
            # The structure is: hash\nparents
            hash_line = data.split('\n')[0].strip()
            parents_line = data.split('\n')[1].strip() if len(data.split('\n')) > 1 else ""

            # Split parents by comma, handling potential empty strings
            parents = [p.strip() for p in parents_line.split(',') if p.strip()]

            parsed_commits.append((hash_line, parents))
        except IndexError:
            # Handle malformed entries if they occur
            continue
    return parsed_commits

def calculate_branches_per_commit(parsed_commits):
    """
    Calculates the number of branches (or parents) for each commit.
    In a standard DAG, the number of parents indicates the merge complexity
    at that commit. A commit with 1 parent is typically a linear commit.
    A commit with 2 or more parents is a merge commit.
    """
    branch_counts = {}
    for commit_hash, parents in parsed_commits:
        # The number of parents directly relates to how many lines of history
        # merged into this commit.
        num_parents = len(parents)
        branch_counts[commit_hash] = num_parents
    return branch_counts

def analyze_commit_history(repo_path):
    """
    Main function to orchestrate the analysis.
    """
    raw_data = get_commit_history(repo_path)
    if not raw_data:
        print("Could not retrieve commit history. Exiting.")
        return

    parsed_commits = parse_commit_data(raw_data)
    branch_counts = calculate_branches_per_commit(parsed_commits)

    print("--- Commit Branch/Parent Analysis ---")
    print(f"Total commits analyzed: {len(parsed_commits)}\n")

    # Sort by commit hash for consistent output (though order from hg log is usually chronological)
    sorted_commits = sorted(branch_counts.items(), key=lambda item: item[0])

    for commit_hash, count in sorted_commits:
        print(f"Commit: {commit_hash[:8]}... | Number of Parents (Merge Level): {count}")

    print("\n--- Summary ---")
    if branch_counts:
        max_parents = max(branch_counts.values())
        min_parents = min(branch_counts.values())
        print(f"Maximum parents found: {max_parents}")
        print(f"Minimum parents found: {min_parents}")
    else:
        print("No commits were successfully parsed.")


if __name__ == '__main__':
    import sys
    if len(sys.argv) != 2:
        print("Usage: python script_name.py <path_to_mercurial_repo>")
    else:
        repo_path = sys.argv[1]
        analyze_commit_history(repo_path)

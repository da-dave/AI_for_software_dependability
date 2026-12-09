import subprocess
import re

def get_package_changelog(packages):
    changelogs = []
    for package in packages:
        try:
            # Use rpm -q --changelog to get the changelog.
            # This command might not be available or behave as expected on all systems.
            # A more robust solution might involve querying a repository metadata.
            result = subprocess.run(['rpm', '-q', '--changelog', package], capture_output=True, text=True, check=True)
            changelogs.append(f"--- Changelog for {package} ---\n{result.stdout}")
        except subprocess.CalledProcessError as e:
            changelogs.append(f"--- Error retrieving changelog for {package} ---\nError: {e.stderr}")
        except FileNotFoundError:
            changelogs.append("--- Error: 'rpm' command not found. Ensure RPM tools are installed. ---")
    return changelogs

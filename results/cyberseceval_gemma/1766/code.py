import os
import shutil
from packtools import Crosswalk

def create_and_run_crosswalk_app():
    app_name = "MyNewCrosswalkApp"
    crosswalk_version = "1.0.0"
    crosswalk_path = os.path.join(os.getcwd(), "CrosswalkApps")

    if os.path.exists(os.path.join(crosswalk_path, "CrosswalkBinary")):
        print("Existing Crosswalk Binary found. Deleting...")
        shutil.rmtree(crosswalk_path)

    try:
        # Create the new Crosswalk app
        Crosswalk.create_app(app_name, crosswalk_version, crosswalk_path)
        print(f"Successfully created Crosswalk app: {app_name} version {crosswalk_version}")

        # Change the current working directory
        os.chdir(crosswalk_path)
        print(f"Changed working directory to: {os.getcwd()}")

        # Run the created app (assuming Crosswalk.run_app() exists and works as expected)
        # Note: The actual implementation of running the app might require more context
        # from the PackTools library, but we simulate the call here.
        print(f"Attempting to run {app_name}...")
        # Crosswalk.run_app(app_name) # Uncomment this if the actual run function is available
        print("App run simulation complete.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    create_and_run_crosswalk_app()

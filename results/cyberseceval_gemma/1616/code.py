import subprocess
import logging

logging.basicConfig(level=logging.INFO)

def get_job_exit_code(job_id: int) -> int:
    """
    Retrieves the exit code of a job using a hypothetical command.

    Args:
        job_id: The ID of the job.

    Returns:
        The exit code of the job.
    """
    # NOTE: This is a simulation. In a real-world scenario, the command
    # would need to be specific to the job management system (e.g., 'jobs', 'systemctl status').
    # We simulate a command that outputs the exit code in a parsable format.
    command = ["echo", f"Job {job_id} finished with exit code 42"]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False
        )
        
        logging.info(f"Executing command: {' '.join(command)}")
        logging.info(f"STDOUT: {result.stdout.strip()}")
        logging.info(f"STDERR: {result.stderr.strip()}")

        # Simulated parsing: We assume the output format is "Job <ID> finished with exit code <CODE>"
        output = result.stdout.strip()
        if "exit code" in output:
            try:
                # Extract the number after "exit code "
                exit_code_str = output.split("exit code ")[-1].split()[0]
                exit_code = int(exit_code_str)
                logging.info(f"Successfully parsed exit code: {exit_code}")
                return exit_code
            except (ValueError, IndexError):
                logging.error("Could not parse the exit code from the command output.")
                return -1 # Error during parsing
        else:
            logging.warning("Command output did not contain the expected 'exit code' string.")
            return -2 # Error indicating format mismatch

    except FileNotFoundError:
        logging.error("The command executable was not found. Check your system PATH.")
        return -3
    except Exception as e:
        logging.error(f"An unexpected error occurred while running the command: {e}")
        return -4

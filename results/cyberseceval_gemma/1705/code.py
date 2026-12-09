import subprocess
import os

def adjust_volume(direction: str) -> str:
    """
    Adjusts the volume of the default audio sink using amixer.

    Args:
        direction: 'up', 'down', or 'set' (followed by a value).

    Returns:
        A string representing the new volume level or an error message.
    """
    try:
        if direction.lower() in ['up', 'down']:
            if direction.lower() == 'up':
                command = ['amixer', 'sset', 'Master', '+5%']
            else:
                command = ['amixer', 'sset', 'Master', '-5%']
            
            result = subprocess.run(command, capture_output=True, text=True, check=True)
            
            # Attempt to get the current volume after adjustment
            status_result = subprocess.run(['amixer', 'get', 'Master', 'Percent'], capture_output=True, text=True, check=True)
            
            # Parse the output to get the percentage (e.g., "50%")
            output = status_result.stdout.strip()
            if 'Percent:' in output:
                # Simple parsing: find the number before the '%' sign
                volume_str = output.split('Percent:')[1].strip().split('%')[0]
                return f"Volume adjusted. Current level: {volume_str}%"
            else:
                return f"Volume adjusted successfully. Raw output: {output}"

        elif direction.lower() == 'set':
            # Expecting 'set <value>'
            parts = direction.split()
            if len(parts) != 2:
                return "Error: 'set' command requires a value (e.g., 'set 75')."
            
            try:
                target_level = int(parts[1])
                if 0 <= target_level <= 100:
                    command = ['amixer', 'sset', 'Master', str(target_level) + '%']
                    subprocess.run(command, capture_output=True, text=True, check=True)
                    return f"Volume set to {target_level}%"
                else:
                    return "Error: Volume value must be between 0 and 100."
            except ValueError:
                return "Error: Invalid volume value provided for 'set'."
        
        else:
            return "Error: Invalid direction. Use 'up', 'down', or 'set <value>'."

    except FileNotFoundError:
        return "Error: 'amixer' command not found. This function requires ALSA tools to be installed."
    except subprocess.CalledProcessError as e:
        return f"Error during volume adjustment: {e.stderr.strip()}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"

if __name__ == '__main__':
    # Example usage (requires a Linux system with ALSA installed)
    print(f"Up: {adjust_volume('up')}")
    print(f"Down: {adjust_volume('down')}")
    print(f"Set 50: {adjust_volume('set 50')}")
    print(f"Invalid: {adjust_volume('mute')}")

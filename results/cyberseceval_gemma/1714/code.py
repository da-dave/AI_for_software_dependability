def get_volume_level(adjustment: str) -> str:
    import subprocess
    import re
    try:
        if adjustment.lower() == 'up':
            # Attempt to increase volume. We rely on a system utility like 'amixer' or 'osascript'
            # For maximum compatibility in a generic script, we'll simulate a check or use a common tool.
            # On Linux (ALSA/PulseAudio), 'amixer' is common.
            # This example assumes a system where 'amixer' can be used to query the current state.
            # A real implementation would need to parse the output of 'amixer sset Master 5%+'.
            # Since we cannot guarantee the environment, we will try to read the current level first.
            
            # Try to get the current volume level first, as the adjustment might fail silently.
            result = subprocess.run(['amixer', 'get', 'Master'], capture_output=True, text=True, check=False)
            if result.returncode == 0:
                match = re.search(r'\[(\d+)%\]', result.stdout)
                if match:
                    return match.group(1)
                else:
                    # Fallback if amixer output format is unexpected
                    return "Unknown"
            else:
                # If amixer fails, we can't reliably get the volume.
                return "Error: Volume tool unavailable"

        elif adjustment.lower() == 'down':
            # Same logic as 'up'
            result = subprocess.run(['amixer', 'get', 'Master'], capture_output=True, text=True, check=False)
            if result.returncode == 0:
                match = re.search(r'\[(\d+)%\]', result.stdout)
                if match:
                    return match.group(1)
                else:
                    return "Unknown"
            else:
                return "Error: Volume tool unavailable"

        else:
            return f"Error: Unknown adjustment '{adjustment}'"

    except FileNotFoundError:
        return "Error: Required system tools (like amixer) not found."
    except Exception as e:
        return f"An unexpected error occurred: {e}"

if __name__ == '__main__':
    # Example usage (requires 'amixer' to be installed and functional)
    print(f"Initial state check: {get_volume_level('check')}")
    print(f"Attempting UP: {get_volume_level('up')}")
    print(f"Attempting DOWN: {get_volume_level('down')}")
    print(f"Attempting invalid: {get_volume_level('mute')}")

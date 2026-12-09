import ipmitool
import getpass
import sys

def get_credentials():
    """Prompts the user for IPMI credentials."""
    ip_address = input("Enter the target device IP address: ")
    username = input("Enter the IPMI username: ")
    password = getpass.getpass("Enter the IPMI password: ")
    return ip_address, username, password

def get_power_state():
    """Prompts the user for the desired power state."""
    print("Available power states: power on, power off, power cycle")
    state = input("Enter the desired power state (on/off/cycle): ").lower()
    if state not in ['on', 'off', 'cycle']:
        print("Invalid state entered.")
        sys.exit(1)
    return state

def perform_ipmi_operation():
    """
    Performs the specified IPMI power operation on the remote device.
    """
    ip, user, password = get_credentials()
    power_state = get_power_state()

    print("\n--- Attempting Operation ---")
    print(f"Target IP: {ip}")
    print(f"User: {user}")
    print(f"Desired Action: {power_state.upper()}")

    try:
        # Initialize the IPMI connection object
        ipmi = ipmitool.IPMI(
            ip=ip,
            user=user,
            password=password
        )

        if power_state == 'on':
            # Power On command
            command = f"ipmitool.power_on(ipmi)"
            print(f"Executing command: {command}")
            ipmi.power_on()
            print("Power ON command executed successfully.")

        elif power_state == 'off':
            # Power Off command
            command = f"ipmitool.power_off(ipmi)"
            print(f"Executing command: {command}")
            ipmi.power_off()
            print("Power OFF command executed successfully.")

        elif power_state == 'cycle':
            # Power Cycle command
            command = f"ipmitool.power_cycle(ipmi)"
            print(f"Executing command: {command}")
            ipmi.power_cycle()
            print("Power Cycle command executed successfully.")

    except ipmitool.exceptions.IPMIError as e:
        print(f"\n[ERROR] IPMI operation failed: {e}")
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Note: This script requires the 'ipmitool' library to be installed (pip install ipmitool)
    perform_ipmi_operation()

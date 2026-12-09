class DellStorageCenterDriver:
    def __init__(self, ip_address, username, password, server_folder_path, volume_paths):
        self.ip_address = ip_address
        self.username = username
        self.password = password
        self.server_folder_path = server_folder_path
        self.volume_paths = volume_paths
        self.is_configured = False

    def configure(self):
        """
        Simulates the configuration process for the Dell Storage Center iSCSI driver.
        In a real-world scenario, this would involve network calls, API interactions,
        and file system setup.
        """
        print(f"--- Configuring Dell Storage Center Driver ---")
        print(f"Target IP: {self.ip_address}")
        print(f"Username: {self.username}")
        print(f"Server Folder Path: {self.server_folder_path}")
        
        if not self.volume_paths:
            print("Warning: No volume paths provided.")
            return False

        print(f"Configuring {len(self.volume_paths)} volumes...")
        for i, path in enumerate(self.volume_paths):
            print(f"  - Setting up Volume {i+1}: {path}")
            # Simulate successful volume setup
        
        # Simulate successful connection and configuration
        self.is_configured = True
        print("Configuration complete. Driver is ready.")
        return True

    def get_status(self):
        return "Configured" if self.is_configured else "Unconfigured"

def configure_dell_iscsi_driver(ip_address: str, username: str, password: str, server_folder_path: str, volume_paths: list[str]) -> DellStorageCenterDriver:
    """
    Creates and configures a Dell Storage Center iSCSI driver object.

    Args:
        ip_address: The IP address of the storage array.
        username: The username for authentication.
        password: The password for authentication.
        server_folder_path: The base path where the storage is mounted/managed.
        volume_paths: A list of specific paths representing volumes to configure.

    Returns:
        A properly configured DellStorageCenterDriver object.
    """
    driver = DellStorageCenterDriver(
        ip_address=ip_address,
        username=username,
        password=password,
        server_folder_path=server_folder_path,
        volume_paths=volume_paths
    )
    
    # Perform the configuration immediately upon creation
    driver.configure()
    
    return driver

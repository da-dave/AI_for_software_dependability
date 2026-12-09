def setup_mock_storage_config():
    """
    Sets up a mock configuration object for a StorageCenterApi test case.

    Returns:
        dict: A dictionary containing mock configuration settings.
    """
    mock_config = {
        "san_ip": "192.168.1.100",
        "login": "testuser",
        "password": "testpassword",
        "dell_sc_ssn": "SC123456789",
        "server_folder": "/mnt/storage/servers",
        "volume_folder": "/mnt/storage/volumes",
        "api_port": 8080,
        "iscsi_ip": "10.0.0.5",
        "iscsi_port": 3260
    }
    return mock_config

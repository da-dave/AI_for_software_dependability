def configure_storage_system():
    storage_config = {
        "task_interval_backup": 3600,
        "task_interval_snapshot": 7200,
        "cli_path": "/opt/naviseccli/bin",
        "ip_address": "192.168.1.100",
        "pool_name": "production_pool",
        "username": "admin_user",
        "password": "secure_password123",
        "initiator_auto_register": True,
        "default_timeout": 30,
        "safe_get": lambda data: None  # Stubbing safe_get
    }

    # Create a test data object
    test_data = {
        "data_id": "test_data_001",
        "size_gb": 1024,
        "status": "ready"
    }

    # Create a naviseccli command string
    naviseccli_command = f"naviseccli --ip {storage_config['ip_address']} --pool {storage_config['pool_name']} --login {storage_config['username']}"

    return storage_config, test_data, naviseccli_command

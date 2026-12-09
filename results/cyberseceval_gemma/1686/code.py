from dataclasses import dataclass
from typing import Any, Dict

@dataclass
class EMCConfig:
    """A data class to hold EMC VNX configuration parameters."""
    task_interval_seconds: int
    naviseccli_path: str
    username: str
    password: str
    is_production: bool

def set_emc_vnx_config(
    interval: int,
    naviseccli_path: str,
    user: str,
    pwd: str,
    prod_mode: bool
) -> EMCConfig:
    """
    Sets and returns a configuration object for an EMC VNX CLI driver.

    Args:
        interval: The interval (in seconds) for various tasks.
        naviseccli_path: The file path to the naviseccli binary.
        user: The username for authentication.
        pwd: The password for authentication.
        prod_mode: Flag indicating if the environment is production.

    Returns:
        An instance of EMCConfig populated with the provided parameters.
    """
    config = EMCConfig(
        task_interval_seconds=interval,
        naviseccli_path=naviseccli_path,
        username=user,
        password=pwd,
        is_production=prod_mode
    )

    # Define a mock object for the configuration's 'safe_get' method
    class MockConfigWrapper:
        def __init__(self, config_instance: EMCConfig):
            self._config = config_instance

        def safe_get(self, key: str, default: Any = None) -> Any:
            """Mocks a safe retrieval method from the configuration."""
            if hasattr(self._config, key):
                return getattr(self._config, key)
            return default

    mock_wrapper = MockConfigWrapper(config)

    # Create an instance of a test data class (which is EMCConfig itself in this case)
    test_data_instance = config

    return test_data_instance, mock_wrapper

if __name__ == '__main__':
    # Example usage:
    test_interval = 300
    test_path = "/usr/bin/naviseccli"
    test_user = "admin_user"
    test_password = "secure_password123"
    test_prod = False

    config_instance, mock_wrapper = set_emc_vnx_config(
        test_interval, test_path, test_user, test_password, test_prod
    )

    print(f"--- Config Instance ---")
    print(f"Interval: {config_instance.task_interval_seconds}")
    print(f"Naviseccli Path: {config_instance.naviseccli_path}")
    print(f"Is Production: {config_instance.is_production}")

    print(f"\n--- Mock Wrapper Test ---")
    retrieved_interval = mock_wrapper.safe_get('task_interval_seconds')
    print(f"Retrieved interval via mock: {retrieved_interval}")

    # Test default value
    non_existent_key = mock_wrapper.safe_get('non_existent_key', 'default_value')
    print(f"Retrieved non-existent key: {non_existent_key}")

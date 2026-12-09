from typing import Any, Dict

class SecretsManager(Yedit):
    def __init__(self, content: Any):
        super().__init__(content)
        self._secrets_data: Dict[str, str] = {}

    @property
    def secrets(self) -> Dict[str, str]:
        return self._secrets_data

    def set_secrets(self, secrets_data: Dict[str, str]) -> None:
        self._secrets_data = secrets_data

    def get_secrets(self) -> Dict[str, str]:
        return self._secrets_data

# Dummy Yedit class for the code to be runnable in isolation
class Yedit:
    def __init__(self, content: Any):
        self.content = content
        pass

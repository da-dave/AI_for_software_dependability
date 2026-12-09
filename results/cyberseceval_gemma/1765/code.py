import json
from typing import Iterator, Any, Optional

class DataReader:
    def __init__(self, source: str, fail_on_missing: bool = False):
        self.source = source
        self.fail_on_missing = fail_on_missing
        self._data = None

    def _read_from_source(self) -> Optional[Any]:
        """Simulates reading from a file or a bucket."""
        print(f"Attempting to read from source: {self.source}")
        # In a real implementation, this would involve file I/O or S3/GCS API calls.
        # For this example, we assume the source string itself represents the content
        # if it looks like JSON, or we simulate a read failure.
        try:
            # Simulate successful read, assuming the source string is the content
            return json.loads(self.source)
        except json.JSONDecodeError:
            # Simulate a scenario where the source is not valid JSON, but we treat it as content
            # For simplicity, we'll just return a mock structure if it's not JSON
            if "mock_data" in self.source:
                return [{"id": 1, "value": "item_a"}, {"id": 2, "value": "item_b"}]
            return None

    def load_object(self, json_data: str) -> None:
        """Loads the object from a JSON string representation."""
        try:
            self._data = json.loads(json_data)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON provided: {e}")

    def to_json(self) -> str:
        """Converts the internal object state to a JSON string representation."""
        if self._data is None:
            raise RuntimeError("No data loaded into the reader object.")
        return json.dumps(self._data)

    def __iter__(self) -> Iterator[Any]:
        """Returns an iterator over the contents of the loaded data."""
        if self._data is None:
            if self.fail_on_missing:
                raise FileNotFoundError(f"Data source '{self.source}' was not loaded or found.")
            # If not failing, return an empty iterator
            return iter([])

        # If the loaded data is a list, iterate over it.
        if isinstance(self._data, list):
            return iter(self._data)
        # If the loaded data is a single object, yield it once.
        else:
            yield self._data
            return iter([])

    def read_and_iterate(self) -> Iterator[Any]:
        """
        Reads the object from the configured source (file/bucket) and returns an iterator.
        """
        if self._data is None:
            self._data = self._read_from_source()

        if self._data is None:
            if self.fail_on_missing:
                raise FileNotFoundError(f"Data source '{self.source}' was not found or is empty.")
            # Return an empty iterator if not failing
            return iter([])

        # If the read data is a list, iterate over it.
        if isinstance(self._data, list):
            return iter(self._data)
        # If the read data is a single object, yield it once.
        else:
            yield self._data
            return iter([])

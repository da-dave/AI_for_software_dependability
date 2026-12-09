import json
from typing import Dict, Callable, Any

class JSONParser:
    """
    A class for parsing and creating JSON objects, supporting a factory pattern
    for subclass instantiation.
    """
    _factory_registry: Dict[str, Callable[['JSONParser', Dict[str, Any]], 'JSONParser']] = {}

    def __init__(self, data: Dict[str, Any] = None):
        self._data = data if data is not None else {}

    def to_json_string(self) -> str:
        """Converts the current object's data into a JSON formatted string."""
        return json.dumps(self._data)

    @classmethod
    def from_json_string(cls, json_string: str) -> 'JSONParser':
        """Creates a new instance from a JSON string."""
        try:
            data = json.loads(json_string)
            return cls(data=data)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON string provided: {e}")

    @classmethod
    def register_factory(cls, factory_id: str, factory_func: Callable[['JSONParser', Dict[str, Any]], 'JSONParser']):
        """
        Registers a factory function keyed by a unique ID.
        The factory function must accept (instance, data) and return an instance.
        """
        if not callable(factory_func):
            raise TypeError("The provided factory function must be callable.")
        cls._factory_registry[factory_id] = factory_func

    @classmethod
    def create_from_factory(cls, factory_id: str, data: Dict[str, Any]) -> 'JSONParser':
        """
        Creates a new instance using the registered factory function associated with factory_id.
        """
        if factory_id not in cls._factory_registry:
            raise KeyError(f"No factory registered with ID: {factory_id}")
        
        factory_func = cls._factory_registry[factory_id]
        # The factory function is expected to handle the creation logic, 
        # potentially overriding base class behavior.
        return factory_func(cls(), data)

    @classmethod
    def get_factory_registry(cls) -> Dict[str, Callable[['JSONParser', Dict[str, Any]], 'JSONParser']]:
        """Returns a copy of the current factory registry."""
        return cls._factory_registry.copy()

# --- Example Usage Demonstration (Not part of the required class structure, but useful for testing) ---

class SpecificObject(JSONParser):
    """A subclass demonstrating how a factory might customize behavior."""
    def __init__(self, data: Dict[str, Any] = None):
        super().__init__(data)
        self.specific_field = data.get("specific_field", "default")
        print(f"SpecificObject initialized with field: {self.specific_field}")

    def custom_method(self):
        return f"This is a specific object instance."

# 1. Define the factory function for SpecificObject
def specific_object_factory(base_instance: JSONParser, data: Dict[str, Any]) -> SpecificObject:
    """Factory function that constructs and returns a SpecificObject."""
    # We must cast the result to the specific type if we want type safety outside the class
    return SpecificObject(data=data)

# 2. Register the factory
JSONParser.register_factory("specific_id", specific_object_factory)

# 3. Test creation via factory
test_data = {"id": 101, "specific_field": "custom_value"}
try:
    instance_from_factory = JSONParser.create_from_factory("specific_id", test_data)
    
    # Check if the returned object is indeed the subclass
    if isinstance(instance_from_factory, SpecificObject):
        print(f"Successfully created subclass instance via factory: {instance_from_factory.custom_method()}")
    
    # Test JSON serialization
    print(f"JSON String: {instance_from_factory.to_json_string()}")

    # Test deserialization
    reloaded_instance = JSONParser.from_json_string(instance_from_factory.to_json_string())
    print(f"Reloaded data check: {reloaded_instance._data}")

except (KeyError, ValueError) as e:
    print(f"Error during test: {e}")

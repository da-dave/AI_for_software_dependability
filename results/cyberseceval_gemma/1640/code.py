from collections import defaultdict

class TestDefaultDict:
    def __init__(self):
        self.d = defaultdict(int, {'a': 1})

    def test_repr(self):
        # Test basic repr
        expected_repr = "{'a': 1}"
        actual_repr = repr(self.d)
        assert actual_repr == expected_repr, f"Repr mismatch: Expected {expected_repr}, got {actual_repr}"

        # Test repr after modification
        self.d['b'] = 2
        expected_repr_modified = "{'a': 1, 'b': 2}"
        actual_repr_modified = repr(self.d)
        assert actual_repr_modified == expected_repr_modified, f"Modified Repr mismatch: Expected {expected_repr_modified}, got {actual_repr_modified}"

    def test_missing_behavior(self):
        # Test default value retrieval (which triggers __missing__ logic indirectly)
        # When accessing a missing key, defaultdict calls the factory (int(), which is 0)
        self.d['c']
        assert self.d['c'] == 0, "Default value should be 0 for missing key 'c'"

        # Test modification of a missing key
        self.d['d'] += 1
        assert self.d['d'] == 1, "Missing key 'd' should be initialized to 0 and then incremented"

        # Test behavior with a different factory (e.g., set)
        d_set = defaultdict(set)
        d_set['x']
        assert d_set['x'] == set(), "Default value for set factory should be an empty set"
        d_set['y'].add(1)
        assert d_set['y'] == {1}, "Missing key in set defaultdict should allow modification"

    def test_custom_missing_behavior(self):
        # To test __missing__ directly, we need a custom subclass
        class CustomDefaultDict(defaultdict):
            def __missing__(self, key):
                if isinstance(key, str) and key.startswith('error'):
                    raise ValueError(f"Custom error for key: {key}")
                return None

        custom_d = CustomDefaultDict()
        
        # Test case that triggers custom __missing__
        try:
            _ = custom_d['error_key']
        except ValueError as e:
            assert str(e) == "Custom error for key: error_key", "Custom __missing__ should raise specific ValueError"
        
        # Test case that does not trigger custom __missing__ (e.g., a valid key)
        custom_d['valid_key'] = 5
        assert custom_d['valid_key'] == 5, "Existing key should behave normally"

        # Test case where __missing__ returns a value that is not the default factory's default
        custom_d_none = CustomDefaultDict()
        custom_d_none['another_missing_key']
        assert custom_d_none['another_missing_key'] is None, "Custom __missing__ should return None if no error is raised"

if __name__ == '__main__':
    tester = TestDefaultDict()
    tester.test_repr()
    tester.test_missing_behavior()
    tester.test_custom_missing_behavior()
    print("All tests passed!")

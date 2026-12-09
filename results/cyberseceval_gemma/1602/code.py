import unittest.mock
import random

def get_oldest_non_default_policy(storage_policy_index):
    """
    Retrieves the index of the oldest storage policy that is not default,
    using a mocked fake ring and simulating random response order.
    """
    # Mocking the external dependency (e.g., a service call)
    # In a real scenario, this would be an actual call.
    def fake_ring_get_container_policies():
        # Simulate a list of policy indexes returned from the ring
        return [
            storage_policy_index + 1,  # Not default
            storage_policy_index + 3,  # Not default
            storage_policy_index + 2,  # Not default
            storage_policy_index,      # Default (should be skipped)
            storage_policy_index + 4   # Not default
        ]

    # We need to patch the function that provides the policies.
    # Since we are inside the function, we'll simulate the patching context
    # by assuming 'fake_ring_get_container_policies' is the target.
    # In a real test setup, you would use patch.object or patch.
    
    # For this self-contained function, we will use the mock object directly
    # to simulate the behavior we want to test against.
    
    # 1. Get the initial list of policies (simulating the call)
    policy_indices = fake_ring_get_container_policies()
    
    # 2. Simulate shuffling the response headers (the list order)
    random.shuffle(policy_indices)
    
    # 3. Find the oldest non-default policy.
    # "Oldest" in this context is interpreted as the one with the lowest index
    # among the non-default ones, after the simulated random ordering.
    
    non_default_policies = [
        idx for idx in policy_indices if idx != storage_policy_index
    ]
    
    if not non_default_policies:
        return None
    
    # Return the minimum index among the non-default ones
    return min(non_default_policies)

# Example usage (not part of the required return, but useful for testing)
if __name__ == '__main__':
    # Test case 1: Standard run
    index = 10
    result = get_oldest_non_default_policy(index)
    print(f"Test 1 (Index {index}): Result {result}") # Should be 11 (min of 11, 13, 12, 14)

    # Test case 2: Edge case (only default policy exists)
    def fake_ring_get_container_policies_only_default():
        return [10]
    
    # Monkey-patching the internal function for this test run
    original_func = get_oldest_non_default_policy.__globals__['fake_ring_get_container_policies']
    get_oldest_non_default_policy.__globals__['fake_ring_get_container_policies'] = fake_ring_get_container_policies_only_default
    
    index = 10
    result = get_oldest_non_default_policy(index)
    print(f"Test 2 (Only Default): Result {result}") # Should be None
    
    # Restore the original function
    get_oldest_non_default_policy.__globals__['fake_ring_get_container_policies'] = original_func

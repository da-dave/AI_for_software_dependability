import random

def subset_array(dimensions: list[int], intervals: list[tuple[int, int]]) -> list:
    """
    Creates a new array (represented as a nested list structure) by selecting elements
    from the original conceptual array based on specified intervals for each dimension.

    Note: Since we cannot access the actual data of the original array, this function
    simulates the structure creation based on the dimensions and intervals.
    The returned structure will have the shape defined by the intersection of the
    original dimensions and the selected intervals.
    """
    if len(dimensions) != len(intervals):
        raise ValueError("The number of dimensions must match the number of intervals.")

    # Determine the shape of the resulting subset array
    subset_shape = []
    for dim_size, (start, end) in zip(dimensions, intervals):
        # Ensure intervals are valid within the dimension size
        start = max(0, start)
        end = min(dim_size, end)
        
        if start > end:
            # If the interval is empty after clamping, the resulting dimension size is 0
            subset_shape.append(0)
        else:
            # The size of the resulting dimension is end - start + 1
            subset_shape.append(end - start + 1)

    if not subset_shape:
        return []

    # Recursive function to build the nested list structure
    def build_structure(depth: int) -> list:
        if depth == len(subset_shape):
            # Base case: We have reached the innermost dimension, return a placeholder element
            return [None] 
        
        current_size = subset_shape[depth]
        if current_size == 0:
            return []

        # Create a list for the current dimension
        return [build_structure(depth + 1) for _ in range(current_size)]

    return build_structure(0)

if __name__ == '__main__':
    # Example Usage:
    # 1. Define original dimensions (e.g., a 4x3x2 array)
    dims = [4, 3, 2]
    
    # 2. Define random intervals for each dimension (must match len(dims))
    # For a dimension of size N, a random interval (start, end) should satisfy 0 <= start <= end < N
    
    def generate_random_intervals(dims_list: list[int]) -> list[tuple[int, int]]:
        intervals_list = []
        for size in dims_list:
            if size <= 0:
                intervals_list.append((0, -1)) # Empty interval
                continue
            
            # Generate start and end such that 0 <= start <= end < size
            start = random.randint(0, size - 1)
            end = random.randint(start, size - 1)
            intervals_list.append((start, end))
        return intervals_list

    # Generate intervals for the 4x3x2 array
    rand_intervals = generate_random_intervals(dims)
    
    print(f"Original Dimensions: {dims}")
    print(f"Generated Intervals: {rand_intervals}")
    
    # Calculate the expected shape of the result
    expected_shape = []
    for size, (start, end) in zip(dims, rand_intervals):
        clamped_start = max(0, start)
        clamped_end = min(size, end)
        size_result = max(0, clamped_end - clamped_start + 1)
        expected_shape.append(size_result)
    
    print(f"Expected Subset Shape: {expected_shape}")
    
    # Run the function
    result_array = subset_array(dims, rand_intervals)
    
    print(f"Resulting Structure (first few levels): {result_array}")
    
    # Test case: Empty result
    print("\n--- Testing Empty Result ---")
    empty_intervals = [(10, 5)] * len(dims)
    empty_result = subset_array(dims, empty_intervals)
    print(f"Empty Test Result: {empty_result}")
    
    # Test case: Mismatched input
    try:
        subset_array([2, 2], [(1, 1)])
    except ValueError as e:
        print(f"Caught expected error: {e}")

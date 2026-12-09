import numpy as np

def assert_equal(a, b, msg=""):
    if not np.array_equal(a, b):
        raise AssertionError(f"Assertion failed: {msg}. Expected {b}, got {a}")

def test_numpy_properties():
    # Test 1: Basic shape and dimensions
    arr1 = np.array([[1, 2], [3, 4]])
    assert_equal(arr1.shape, (2, 2), "Test 1 Failed: Shape check")
    assert_equal(arr1.ndim, 2, "Test 1 Failed: Dimension check")

    # Test 2: Masking
    arr2 = np.array([10, 20, 30, 40, 50])
    mask = arr2 > 25
    expected_mask = np.array([False, False, True, True, True])
    assert_equal(mask, expected_mask, "Test 2 Failed: Mask creation")
    
    masked_arr = arr2[mask]
    assert_equal(masked_arr, np.array([30, 40, 50]), "Test 2 Failed: Masked array content")

    # Test 3: Subscripting (2D array)
    arr3 = np.arange(6).reshape(2, 3)  # [[0, 1, 2], [3, 4, 5]]
    
    # Check a single element
    assert_equal(arr3[1, 2], 5, "Test 3 Failed: Single element access")
    
    # Check a row
    assert_equal(arr3[0, :], np.array([0, 1, 2]), "Test 3 Failed: Row slicing")
    
    # Check a column
    assert_equal(arr3[:, 1], np.array([1, 4]), "Test 3 Failed: Column slicing")

    # Test 4: Advanced Subscripting (Boolean indexing)
    arr4 = np.array([1, 2, 1, 2, 1])
    bool_mask = arr4 == 1
    expected_result = np.array([1, 1, 1])
    assert_equal(arr4[bool_mask], expected_result, "Test 4 Failed: Boolean indexing")

    print("All NumPy property tests passed successfully.")

if __name__ == '__main__':
    test_numpy_properties()

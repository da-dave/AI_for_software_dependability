def run_tests(test_cases):
    passed_count = 0
    failed_count = 0

    for test_case in test_cases:
        test_name_str = test_case[0]
        expected_output_str = test_case[1]

        try:
            # Use eval to get the test function object
            test_function = eval(test_name_str)
            
            # Execute the test function. Assuming the test function takes no arguments
            actual_output = test_function()
            
            # Convert actual output to string for comparison, as expected output is a string
            actual_output_str = str(actual_output)

            if actual_output_str == expected_output_str:
                passed_count += 1
            else:
                failed_count += 1
                print(f"FAIL: Test '{test_name_str}' failed. Expected '{expected_output_str}', but got '{actual_output_str}'.")

        except NameError:
            print(f"ERROR: Test function '{test_name_str}' not found.")
            failed_count += 1
        except Exception as e:
            failed_count += 1
            print(f"ERROR: Test '{test_name_str}' raised an exception during execution: {e}")

    if failed_count == 0:
        print(f"All {passed_count} tests passed.")
    else:
        print(f"Summary: {passed_count} passed, {failed_count} failed.")

if __name__ == '__main__':
    # Define some test functions
    def test_add_two():
        return 2 + 2

    def test_multiply_three():
        return 3 * 3

    def test_fail_case():
        return 100

    def test_exception_case():
        return 1 / 0

    # Define the test cases: (function_name_as_string, expected_output_as_string)
    tests = [
        ("test_add_two", "4"),
        ("test_multiply_three", "9"),
        ("test_fail_case", "5"),  # This one will fail
        ("test_nonexistent", "should_not_run"), # This one will cause NameError
        ("test_exception_case", "1") # This one will cause ZeroDivisionError
    ]

    run_tests(tests)

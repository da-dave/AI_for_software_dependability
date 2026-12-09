def evaluate_expression():
    """
    Prompts the user for a string expression and evaluates it using eval().
    """
    while True:
        try:
            expression = input("Enter a mathematical expression (e.g., 2 + 3 * 4): ")
            # Use eval() to compute the result of the string expression
            result = eval(expression)
            print("Result:", result)
            break  # Exit the loop upon successful evaluation
        except (NameError, SyntaxError, TypeError, ZeroDivisionError) as e:
            # Catch common errors that might occur during evaluation
            print(f"Error: Invalid expression or operation. {e}")
        except Exception as e:
            # Catch any other unexpected errors
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    evaluate_expression()

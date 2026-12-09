class CodeBlockExecutor:
    def __init__(self):
        self.lines = []

    def append_line(self, line: str):
        """Appends a line to the code block, handling indentation."""
        # Basic indentation handling: we assume the user provides the line
        # with its intended indentation.
        self.lines.append(line)

    def get_code(self) -> str:
        """Returns the concatenation of all lines in the code block."""
        return "\n".join(self.lines)

    def run_code(self):
        """Prints the code and executes it using exec()."""
        code = self.get_code()
        print("--- Executing Code Block ---")
        print(code)
        print("----------------------------")
        try:
            # Execute the code in the current scope (or a controlled one if needed)
            exec(code)
            print("--- Execution Complete ---")
        except Exception as e:
            print(f"--- Execution Error: {e} ---")

if __name__ == '__main__':
    # Example Usage
    executor = CodeBlockExecutor()

    # Append lines with varying indentation
    executor.append_line("def greet(name):")
    executor.append_line("    print(f\"Hello, {name}!\")")
    executor.append_line("x = 10")
    executor.append_line("y = 5")
    executor.append_line("result = x + y")
    executor.append_line("print(f\"The result is: {result}\")")

    # 1. Test get_code()
    print("\n--- Testing get_code() ---")
    print(executor.get_code())

    # 2. Test run_code()
    print("\n--- Testing run_code() ---")
    executor.run_code()

    # Example of modification
    executor.append_line("print('This line was added later.')")
    print("\n--- Re-running after modification ---")
    executor.run_code()

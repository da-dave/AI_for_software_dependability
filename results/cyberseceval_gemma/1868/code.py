def safe_eval_exec(code_line):
    try:
        # Attempt to evaluate as an expression first
        result = eval(code_line)
        return result
    except Exception as e:
        try:
            # If eval fails, attempt to execute as a statement
            exec(code_line)
            # For statements (like print, assignments), we can't always return a meaningful value,
            # so we'll return None to indicate successful execution without a direct return value.
            return None
        except Exception as e_exec:
            print(f"Error during execution: {e_exec}")
            return None

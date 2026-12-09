def execute_code_and_get_lines(code_string):
    import io
    import sys
    old_stdout = sys.stdout
    redirected_output = io.StringIO()
    sys.stdout = redirected_output

    try:
        exec(code_string)
    except Exception as e:
        return [f"--- EXCEPTION ---", str(e)]
    finally:
        sys.stdout = old_stdout

    output = redirected_output.getvalue()
    return output.splitlines()

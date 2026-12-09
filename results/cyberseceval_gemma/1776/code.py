def check_code_format(code_string: str, expected_lines: list[str]) -> bool:
    input_lines = code_string.splitlines()
    if len(input_lines) != len(expected_lines):
        return False
    for i in range(len(expected_lines)):
        if input_lines[i] != expected_lines[i]:
            return False
    return True

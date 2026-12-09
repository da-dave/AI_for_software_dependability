def parse_string(input_str):
    try:
        parts = input_str.split(',')
        if len(parts) != 5:
            raise ValueError("Input string must contain exactly 5 comma-separated values.")

        type_val = parts[0].strip()
        intensity_str = parts[1].strip()
        size_str = parts[2].strip()
        generation_str = parts[3].strip()
        choice_str = parts[4].strip()

        # Use eval() to convert string values to integers
        intensity = eval(intensity_str)
        size = eval(size_str)
        generation = eval(generation_str)
        choice = eval(choice_str)

        if not isinstance(intensity, int) or not isinstance(size, int) or not isinstance(generation, int) or not isinstance(choice, int):
            raise ValueError("Intensity, size, generation, and choice must be convertible to integers.")

        return {
            "type": type_val,
            "intensity": intensity,
            "size": size,
            "generation": generation,
            "choice": choice
        }
    except Exception as e:
        raise ValueError(f"Invalid input string format or content: {e}")

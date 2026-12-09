import itertools

def generate_and_save_candidates(generator_func, max_size, variable_size=None, filename="candidates.txt"):
    """
    Generates a set of candidates using a generator function, with a fixed maximum size,
    and optionally a variable size parameter.

    Args:
        generator_func (callable): A generator function that yields candidate sets.
        max_size (int): The fixed maximum size for each candidate set.
        variable_size (int, optional): An optional size parameter. If provided,
                                       the generator function is expected to use it.
        filename (str, optional): The name of the file to save the candidates to.

    Raises:
        AssertionError: If the length of any generated candidate set does not equal max_size.
    """
    candidates = []
    for candidate_set in generator_func(variable_size):
        assert len(candidate_set) == max_size, f"Candidate set size mismatch. Expected {max_size}, got {len(candidate_set)}"
        candidates.append(candidate_set)

    # Save candidates to file
    with open(filename, 'w') as f:
        for candidate in candidates:
            # Assuming candidate is an iterable (like a list or tuple)
            f.write(','.join(map(str, candidate)) + '\n')

    return candidates

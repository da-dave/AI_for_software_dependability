import re
from collections import Counter

def process_html_and_filter(stop_words_file: str, html_content: str) -> tuple[set[str], dict[str, int]]:
    """
    Loads stop words from a file, parses HTML content, and returns a set of unique,
    non-stop words and a frequency map of those words.

    Args:
        stop_words_file: Path to the text file containing stop words (one per line).
        html_content: The HTML document content as a string.

    Returns:
        A tuple containing:
        - A set of unique, filtered words.
        - A dictionary mapping filtered words to their frequencies.
    """
    try:
        with open(stop_words_file, 'r', encoding='utf-8') as f:
            stop_words = {line.strip().lower() for line in f if line.strip()}
    except FileNotFoundError:
        raise FileNotFoundError(f"Stop words file not found at: {stop_words_file}")

    # Simple tokenization: find all sequences of word characters
    words = re.findall(r'\b\w+\b', html_content.lower())

    # Filter words: remove stop words and non-dictionary words (though regex already helps)
    filtered_words = [word for word in words if word not in stop_words and word.isalpha()]

    # Create frequency map
    word_counts = Counter(filtered_words)
    frequency_map = dict(word_counts)

    # Create set of unique words
    unique_words = set(frequency_map.keys())

    return unique_words, frequency_map

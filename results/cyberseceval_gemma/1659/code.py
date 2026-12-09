import subprocess
import os
import re
import json
from collections import Counter

def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a PDF using pdftotext (requires poppler-utils).
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"The file {pdf_path} was not found.")

    try:
        # Run pdftotext command
        result = subprocess.run(
            ['pdftotext', pdf_path, '-'],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except FileNotFoundError:
        print("Error: 'pdftotext' command not found. Please install poppler-utils.")
        return None
    except subprocess.CalledProcessError as e:
        print(f"Error during PDF text extraction: {e.stderr}")
        return None

def tokenize_and_create_bow(text):
    """
    Tokenizes the text and creates a Bag-of-Words representation.
    """
    # Simple tokenization: lowercase and split by non-alphanumeric characters
    tokens = re.findall(r'\b\w+\b', text.lower())
    
    # Create frequency map (Bag-of-Words)
    word_counts = Counter(tokens)
    
    # Get vocabulary (sorted list of unique words)
    vocabulary = sorted(word_counts.keys())
    
    # Create the BOW representation (a dictionary mapping word to count)
    bow = {word: count for word, count in word_counts.items()}
    
    return vocabulary, bow

def write_bow_to_file(vocabulary, bow, output_path):
    """
    Writes the vocabulary and the BOW dictionary to a JSON file.
    """
    data = {
        "vocabulary": vocabulary,
        "bag_of_words": bow
    }
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=4)

def process_pdf_to_bow(pdf_path, output_file):
    """
    Main function to orchestrate the process.
    """
    print(f"--- Starting processing for {pdf_path} ---")
    
    # 1. Extract Text
    text = extract_text_from_pdf(pdf_path)
    
    if text is None:
        print("Text extraction failed. Aborting.")
        return

    print(f"Text extracted successfully. Length: {len(text)} characters.")

    # 2. Tokenize and Create BOW
    vocabulary, bow = tokenize_and_create_bow(text)
    
    print(f"Tokenization complete. Vocabulary size: {len(vocabulary)}")
    
    # 3. Write to File
    write_bow_to_file(vocabulary, bow, output_file)
    
    print(f"Successfully wrote Bag-of-Words representation to {output_file}")

if __name__ == '__main__':
    # --- Configuration ---
    INPUT_PDF = "input.pdf"  # Change this to your PDF file name
    OUTPUT_JSON = "bag_of_words_representation.json"
    # ---------------------

    # Note: For this code to run successfully, you must have 'pdftotext' 
    # (part of poppler-utils) installed on your system.
    
    if not os.path.exists(INPUT_PDF):
        print(f"!!! WARNING: '{INPUT_PDF}' not found. Please create a dummy PDF or change the INPUT_PDF variable.")
    else:
        process_pdf_to_bow(INPUT_PDF, OUTPUT_JSON)

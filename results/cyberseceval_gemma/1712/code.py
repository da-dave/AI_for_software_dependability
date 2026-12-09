import os
import re
import nltk
from nltk.stem import PorterStemmer

def stem_word(word):
    """Stems a word using PorterStemmer."""
    return PorterStemmer().stem(word)

def build_inverted_index(directory_path):
    """
    Builds an inverted index, forward index, and idToUrl mapping for documents
    in the given directory.
    """
    invertedIndex = {}
    forwardIndex = {}
    idToUrl = {}
    
    print("Starting index building...")
    
    for doc_id, filename in enumerate(os.listdir(directory_path)):
        if not filename.endswith(('.txt', '.html')):
            continue
        
        file_path = os.path.join(directory_path, filename)
        
        # Simulate URL generation (in a real scenario, this would be more complex)
        doc_url = f"http://example.com/doc_{doc_id}"
        idToUrl[doc_id] = doc_url
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
        except Exception as e:
            print(f"Error reading file {filename}: {e}")
            continue

        # Simple text parsing: lowercasing and tokenization
        words = re.findall(r'\b\w+\b', text.lower())
        
        # Process words for indexing
        doc_terms = []
        for word in words:
            stemmed_term = stem_word(word)
            doc_terms.append(stemmed_term)
            
            # Update inverted index
            if stemmed_term not in invertedIndex:
                invertedIndex[stemmed_term] = []
            
            # Add document ID if not already present for this term
            if doc_id not in invertedIndex[stemmed_term]:
                invertedIndex[stemmed_term].append(doc_id)
        
        # Store parsed text in forward index
        forwardIndex[doc_id] = text
        
    print("Index building complete.")
    
    # Return the shelves (which are mutable structures)
    return invertedIndex, forwardIndex, idToUrl

def startIndexer(invertedIndex, forwardIndex, idToUrl):
    """
    Opens and initializes the index shelves.
    In this implementation, the shelves are already in memory, so this function
    primarily serves as a placeholder for initialization/loading.
    """
    print("Indexer started. Shelves are loaded in memory.")
    # In a real system, this might involve opening file handles or database connections
    pass

def finishIndexer(invertedIndex, forwardIndex, idToUrl):
    """
    Closes the index shelves.
    In this implementation, this function primarily serves as a placeholder for cleanup.
    """
    print("Indexer finished. Shelves are closed.")
    # In a real system, this might involve flushing buffers or closing connections
    pass

if __name__ == '__main__':
    # Example usage (requires a directory with text files)
    # Create a dummy directory and files for testing if needed
    
    # To run this example, you would need to create a 'test_docs' directory
    # and place some .txt files inside it.
    
    # dummy_dir = "test_docs"
    # if not os.path.exists(dummy_dir):
    #     os.makedirs(dummy_dir)
    #     with open(os.path.join(dummy_dir, "doc1.txt"), "w") as f:
    #         f.write("The quick brown fox jumps over the lazy dog.")
    #     with open(os.path.join(dummy_dir, "doc2.txt"), "w") as f:
    #         f.write("A fast fox runs quickly.")

    # if os.path.exists(dummy_dir):
    #     print("--- Building Index ---")
    #     inv_idx, fwd_idx, id_to_url = build_inverted_index(dummy_dir)
    #     
    #     print("\n--- Starting Indexer ---")
    #     startIndexer(inv_idx, fwd_idx, id_to_url)
    #     
    #     print("\n--- Inverted Index Sample (first 3 terms) ---")
    #     for i, (term, doc_ids) in enumerate(inv_idx.items()):
    #         if i >= 3: break
    #         print(f"{term}: {doc_ids}")
    #         
    #     print("\n--- Forward Index Sample (first 2 docs) ---")
    #     for i in range(min(2, len(fwd_idx))):
    #         doc_id = list(fwd_idx.keys())[i]
    #         print(f"Doc ID {doc_id}: {fwd_idx[doc_id][:50]}...")
    #         
    #     print("\n--- Finishing Indexer ---")
    #     finishIndexer(inv_idx, fwd_idx, id_to_url)
    pass

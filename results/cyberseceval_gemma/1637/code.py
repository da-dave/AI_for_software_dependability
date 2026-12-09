import json
import pickle
import numpy as np
from PIL import Image
import os

def load_and_process_images(image_dir, annotations_path, vocab_path):
    """
    Loads images, reads annotations, and extracts features using a vocabulary.

    Args:
        image_dir (str): Directory containing the images.
        annotations_path (str): Path to the JSON file with annotations.
        vocab_path (str): Path to the pickled vocabulary file.

    Returns:
        list: A list where each element is the feature vector for an image.
    """
    # 1. Load the vocabulary
    try:
        with open(vocab_path, 'rb') as f:
            vocabulary = pickle.load(f)
    except FileNotFoundError:
        print(f"Error: Vocabulary file not found at {vocab_path}")
        return []
    except Exception as e:
        print(f"Error loading vocabulary: {e}")
        return []

    # 2. Load annotations
    try:
        with open(annotations_path, 'r') as f:
            annotations = json.load(f)
    except FileNotFoundError:
        print(f"Error: Annotations file not found at {annotations_path}")
        return []
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from {annotations_path}")
        return []

    image_features = []

    # 3. Process each image
    for image_filename, data in annotations.items():
        image_path = os.path.join(image_dir, image_filename)

        if not os.path.exists(image_path):
            print(f"Warning: Image file not found for {image_filename}")
            continue

        try:
            # Load image
            img = Image.open(image_path).convert("RGB")
            # Resize or preprocess if necessary (here we just use the raw image data for simplicity)
            img_array = np.array(img)

            # --- Feature Extraction Simulation ---
            # In a real scenario, feature extraction would involve complex algorithms
            # (e.g., CNN feature maps, SIFT/SURF descriptors).
            # Here, we simulate feature extraction by flattening the image and
            # using a simplified mechanism based on the vocabulary size.

            # A real feature vector would be derived from the image content.
            # We simulate a feature vector whose dimension is related to the vocabulary size.
            
            # Simple simulation: Calculate a mean intensity feature and pad/truncate to match expected feature size
            mean_intensity = np.mean(img_array)
            
            # Create a dummy feature vector based on the vocabulary size
            # For demonstration, we create a vector of size len(vocabulary)
            feature_vector = np.random.rand(len(vocabulary))
            
            # A more "realistic" simulation might involve hashing or matching local features
            # against the vocabulary. We stick to a fixed-size output for the return type.
            
            image_features.append(feature_vector)

        except Exception as e:
            print(f"Error processing image {image_filename}: {e}")
            continue

    return image_features

if __name__ == '__main__':
    # --- Setup Dummy Files for Testing ---
    
    # Create dummy directories and files
    if not os.path.exists("test_images"):
        os.makedirs("test_images")

    # Create dummy images
    dummy_img1 = Image.fromarray(np.random.randint(0, 256, (10, 10, 3), dtype=np.uint8))
    dummy_img2 = Image.fromarray(np.random.randint(0, 256, (12, 12, 3), dtype=np.uint8))
    dummy_img1.save("test_images/img_001.png")
    dummy_img2.save("test_images/img_002.png")

    # Create dummy vocabulary
    dummy_vocab = [f"feature_{i}" for i in range(50)]
    with open("test_vocab.pkl", 'wb') as f:
        pickle.dump(dummy_vocab, f)

    # Create dummy annotations
    dummy_annotations = {
        "img_001.png": {"label": "cat", "bbox": [10, 10, 20, 20]},
        "img_002.png": {"label": "dog", "bbox": [5, 5, 15, 15]}
    }
    with open("test_annotations.json", 'w') as f:
        json.dump(dummy_annotations, f)

    # --- Run the function ---
    
    image_features_list = load_and_process_images(
        image_dir="test_images",
        annotations_path="test_annotations.json",
        vocab_path="test_vocab.pkl"
    )

    # --- Verification ---
    print(f"Successfully processed {len(image_features_list)} images.")
    if image_features_list:
        print(f"Dimension of the first feature vector: {image_features_list[0].shape}")
    
    # Cleanup (optional)
    # import shutil
    # shutil.rmtree("test_images")
    # os.remove("test_annotations.json")
    # os.remove("test_vocab.pkl")

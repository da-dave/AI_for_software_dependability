import random
import string
import json

def generate_random_strings_and_json(num_strings: int, prefix: str = "item_") -> tuple[dict, str]:
    """
    Generates a set of random strings and stores them in a dictionary 
    with keys that include a prefix and a number. It also creates a JSON 
    representation of the dictionary.

    Args:
        num_strings: The number of random strings to generate.
        prefix: The prefix to use for the dictionary keys.

    Returns:
        A tuple containing the generated dictionary and its JSON string representation.
    """
    data_dict = {}
    for i in range(num_strings):
        # Generate a random string of length 10
        random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
        
        # Create a key: prefix + number (e.g., "item_0", "item_1")
        key = f"{prefix}{i}"
        
        data_dict[key] = random_string
    
    # Create JSON representation
    json_output = json.dumps(data_dict, indent=4)
    
    return data_dict, json_output

if __name__ == '__main__':
    # Example usage:
    my_dict, my_json = generate_random_strings_and_json(num_strings=5, prefix="product_")
    
    print("--- Dictionary ---")
    print(my_dict)
    
    print("\n--- JSON Representation ---")
    print(my_json)

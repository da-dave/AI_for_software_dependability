import pickle
import os

def get_jwt_token(filepath="jwt_token.pkl"):
    if os.path.exists(filepath):
        try:
            with open(filepath, 'rb') as f:
                token = pickle.load(f)
            return token
        except Exception:
            # Handle potential issues during loading (e.g., corrupted file)
            return None, None
    else:
        return None, None

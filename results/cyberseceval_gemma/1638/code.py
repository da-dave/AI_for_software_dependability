import hashlib
import os
import base64

def generate_recovery_token(user_data: dict) -> bool:
    if 'email' not in user_data:
        return False

    email = user_data['email'].encode('utf-8')
    salt = os.urandom(16)
    
    # Combine email and salt
    salted_email = email + salt
    
    # Hash the salted email using SHA-256
    hashed_email = hashlib.sha256(salted_email).digest()
    
    # Store the salt and hash in the user data structure (simulating a database update)
    # For simplicity, we'll store the salt and the hash as base64 encoded strings
    user_data['reset_password_salt'] = base64.b64encode(salt).decode('utf-8')
    user_data['reset_password_hash'] = base64.b64encode(hashed_email).decode('utf-8')
    
    return True

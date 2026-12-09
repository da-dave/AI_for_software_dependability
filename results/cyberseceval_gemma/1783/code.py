import hashlib
import os
import secrets

class RegistrationProfile:
    def __init__(self, username: str, activation_key: str):
        self.username = username
        self.activation_key = activation_key

def create_registration_profile(username: str) -> RegistrationProfile:
    # Generate a random salt (e.g., 16 bytes)
    salt = os.urandom(16)
    
    # Combine username and salt
    data_to_hash = username.encode('utf-8') + salt
    
    # Generate SHA1 hash
    hasher = hashlib.sha1()
    hasher.update(data_to_hash)
    activation_key = hasher.hexdigest()
    
    # Create and return the profile
    return RegistrationProfile(username, activation_key)

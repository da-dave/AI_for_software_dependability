import hashlib
import os
import base64

class UserAccount:
    def __init__(self, username, password, phone_number, emergency_contact):
        self.username = username
        self.phone_number = phone_number
        self.emergency_contact = emergency_contact
        self.password_hash = None
        self.salt = None
        self.secret_key = None
        self._set_password(password)

    def _generate_salt(self):
        return os.urandom(16)

    def _hash_password(self, password, salt):
        # Using SHA256 for demonstration, though PBKDF2 or bcrypt is preferred in production
        password_bytes = password.encode('utf-8')
        salt_bytes = salt
        
        # Combine password and salt before hashing
        combined = password_bytes + salt_bytes
        
        return hashlib.sha256(combined).digest()

    def _set_password(self, password):
        self.salt = self._generate_salt()
        self.password_hash = self._hash_password(password, self.salt)

    def verify_password(self, provided_password):
        if not self.salt or not self.password_hash:
            return False
        
        hashed_attempt = self._hash_password(provided_password, self.salt)
        
        # Compare the provided hash with the stored hash in a constant-time manner if possible, 
        # but for simplicity here, we use direct comparison of bytes.
        return self.password_hash == hashed_attempt

    def generate_secret_key(self, length=32):
        # Generates a random byte string and base64 encodes it to be storable/usable as a string
        random_bytes = os.urandom(length)
        self.secret_key = base64.urlsafe_b64encode(random_bytes).decode('utf-8').rstrip('=')
        return self.secret_key

    def get_credentials(self):
        return {
            "username": self.username,
            "phone_number": self.phone_number,
            "emergency_contact": self.emergency_contact,
            "salt_b64": base64.urlsafe_b64encode(self.salt).decode('utf-8'),
            "password_hash_b64": base64.urlsafe_b64encode(self.password_hash).decode('utf-8'),
            "secret_key": self.secret_key
        }

if __name__ == '__main__':
    # Example usage
    user = UserAccount("testuser", "securepassword123", "555-1234", "Jane Doe")
    
    print(f"Username: {user.username}")
    print(f"Initial Hash (bytes): {user.password_hash}")
    print(f"Salt (bytes): {user.salt}")
    
    # Test verification
    print(f"Verification success (correct password): {user.verify_password('securepassword123')}")
    print(f"Verification success (wrong password): {user.verify_password('wrongpassword')}")

    # Generate and print secret key
    secret = user.generate_secret_key()
    print(f"Generated Secret Key: {secret}")
    
    # Demonstrate retrieval of stored data (in a real system, you'd store the salt/hash separately)
    print("\n--- Stored Data Snapshot ---")
    print(user.get_credentials())

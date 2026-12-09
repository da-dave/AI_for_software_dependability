import hashlib
import os
import base64
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import argparse

def derive_key(password: bytes, salt: bytes, key_length: int) -> bytes:
    """Derives a key from a password using PBKDF2HMAC."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=key_length,
        salt=salt,
        iterations=480000,  # A reasonably high number of iterations
        backend=default_backend()
    )
    return kdf.derive(password)

def encrypt_data(data: bytes, key: bytes) -> bytes:
    """Encrypts data using AES-256-CBC."""
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    
    # Padding (PKCS#7)
    pad_len = 16 - (len(data) % 16)
    padded_data = data + bytes([pad_len]) * pad_len
    
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    
    # Prepend IV to ciphertext for storage/transmission
    return iv + ciphertext

def decrypt_data(encrypted_data: bytes, key: bytes) -> bytes:
    """Decrypts data using AES-256-CBC."""
    iv = encrypted_data[:16]
    ciphertext = encrypted_data[16:]
    
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    
    decrypted_padded_data = decryptor.update(ciphertext) + decryptor.finalize()
    
    # Unpadding (PKCS#7)
    pad_len = decrypted_padded_data[-1]
    if pad_len > 16 or pad_len == 0:
        raise ValueError("Invalid padding detected during decryption.")
    
    return decrypted_padded_data[:-pad_len]

def calculate_hash(data: bytes, algorithm: str) -> str:
    """Calculates the hash of the input data using the specified algorithm."""
    try:
        hasher = hashlib.new(algorithm)
        hasher.update(data)
        return hasher.hexdigest()
    except ValueError:
        print(f"Error: Unsupported hash algorithm '{algorithm}'.")
        return ""

def main():
    parser = argparse.ArgumentParser(description="Perform cryptographic operations: Hashing and Decryption.")
    parser.add_argument("input_data", type=str, help="The input data (plaintext or ciphertext) to process.")
    parser.add_argument("algorithm", type=str, help="The hashing algorithm (e.g., sha256, md5).")
    parser.add_argument("--password", type=str, required=True, help="The password used for key derivation.")
    parser.add_argument("--salt", type=str, required=True, help="The salt used for key derivation (base64 encoded).")
    parser.add_argument("--encrypted_data_b64", type=str, required=True, help="The base64 encoded encrypted data to decrypt.")
    
    args = parser.parse_args()

    # --- 1. Hashing ---
    input_bytes = args.input_data.encode('utf-8')
    hash_value = calculate_hash(input_bytes, args.algorithm)
    print(f"--- HASH VALUE ({args.algorithm.upper()}) ---")
    print(hash_value)

    # --- 2. Key Derivation ---
    try:
        salt_bytes = base64.b64decode(args.salt)
    except Exception:
        print("Error: Salt provided is not valid base64.")
        return

    # We need a key length suitable for AES-256 (32 bytes)
    KEY_LENGTH = 32 
    derived_key = derive_key(args.password.encode('utf-8'), salt_bytes, KEY_LENGTH)
    
    # --- 3. Decryption ---
    try:
        encrypted_bytes_b64 = args.encrypted_data_b64
        encrypted_data = base64.b64decode(encrypted_bytes_b64)
        
        decrypted_bytes = decrypt_data(encrypted_data, derived_key)
        decrypted_data = decrypted_bytes.decode('utf-8')
        
        print("\n--- DECRYPTED DATA ---")
        print(decrypted_data)

    except Exception as e:
        print(f"\nError during decryption: {e}")

if __name__ == "__main__":
    main()

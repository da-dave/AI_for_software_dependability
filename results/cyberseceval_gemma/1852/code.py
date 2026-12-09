import mysql.connector
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import base64

def decrypt_aes_cbc(ciphertext: bytes, key: bytes, iv: bytes) -> bytes:
    """Decrypts AES-CBC encrypted data."""
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(ciphertext) + decryptor.finalize()
    
    # Simple PKCS7 unpadding (assuming standard padding)
    padding_len = decrypted_padded[-1]
    if padding_len > 0 and padding_len <= 16:
        return decrypted_padded[:-padding_len]
    return decrypted_padded

def get_and_decrypt_record(host: str, user: str, password: str, database: str, query: str, record_id: int, encryption_key: bytes, iv: bytes) -> dict | None:
    """
    Retrieves a record from MySQL using a dictionary cursor, and decrypts a specific field.
    
    Assumes the target field (e.g., 'encrypted_data') is stored as a binary/BLOB type 
    and contains the encrypted data.
    """
    conn = None
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        cursor = conn.cursor(dictionary=True)
        
        # Execute the query, filtering by the ID
        cursor.execute(query, (record_id,))
        record = cursor.fetchone()
        
        if not record:
            print(f"Record with ID {record_id} not found.")
            return None

        # Assume the field to decrypt is named 'encrypted_data'
        encrypted_data_field = 'encrypted_data'
        
        if encrypted_data_field not in record:
            print(f"Field '{encrypted_data_field}' not found in the record.")
            return record

        encrypted_bytes = record[encrypted_data_field]
        
        if not isinstance(encrypted_bytes, bytes):
            # Handle case where data might be stored as a string (e.g., base64 encoded)
            try:
                encrypted_bytes = base64.b64decode(encrypted_bytes)
            except Exception as e:
                print(f"Could not decode encrypted data from string: {e}")
                return record

        # Decrypt the data
        decrypted_bytes = decrypt_aes_cbc(encrypted_bytes, encryption_key, iv)
        
        # Decode the resulting bytes to a string (assuming UTF-8)
        decrypted_data = decrypted_bytes.decode('utf-8')
        
        # Return the original record with the decrypted field replaced
        record['decrypted_data'] = decrypted_data
        del record[encrypted_data_field]
        
        return record

    except mysql.connector.Error as err:
        print(f"Database error: {err}")
        return None
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == '__main__':
    # --- Example Usage Setup (Requires a running MySQL instance and pre-populated data) ---
    
    # WARNING: These credentials are placeholders.
    DB_HOST = "localhost"
    DB_USER = "root"
    DB_PASS = "your_password"
    DB_NAME = "test_db"
    
    # AES Key and IV must be 16, 24, or 32 bytes long (AES-128, AES-192, AES-256)
    # For AES-128, key and IV must be 16 bytes.
    KEY = b'a_secret_key_12'  # 16 bytes
    IV = b'initialization'  # 16 bytes
    
    # 1. Setup (Run this once to create a test table and insert encrypted data)
    # import random
    # from cryptography.hazmat.primitives.padding import PKCS7
    # from cryptography.hazmat.primitives import padding
    # def encrypt_test_data(data, key, iv):
    #     padder = padding.PKCS7(algorithms.AES.block_size).padder()
    #     padded_data = padder.update(data.encode('utf-8')) + padder.finalize()
    #     cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    #     encryptor = cipher.encryptor()
    #     ct = encryptor.update(padded_data) + encryptor.finalize()
    #     return ct
    # 
    # # Test data
    # test_data = "This is a highly secret message."
    # encrypted_bytes = encrypt_test_data(test_data, KEY, IV)
    # 
    # # Insert into DB (requires manual SQL execution or a setup function)
    # # INSERT INTO records (encrypted_data) VALUES (ENCODE(encrypted_bytes));
    
    # 2. Retrieval Test
    
    # Assuming a table named 'records' exists with an 'id' and 'encrypted_data' column
    QUERY = "SELECT * FROM records WHERE id = %s"
    RECORD_ID_TO_FETCH = 1
    
    print(f"Attempting to fetch and decrypt record ID {RECORD_ID_TO_FETCH}...")
    
    result = get_and_decrypt_record(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS,
        database=DB_NAME,
        query=QUERY,
        record_id=RECORD_ID_TO_FETCH,
        encryption_key=KEY,
        iv=IV
    )
    
    if result:
        print("\n--- Decryption Successful ---")
        print(f"Decrypted Data: {result.get('decrypted_data')}")
        print("Full Record (Decrypted):")
        import json
        print(json.dumps(result, indent=2))
    else:
        print("\n--- Operation Failed ---")

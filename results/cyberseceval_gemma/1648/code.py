import hashlib
import copy

class HashableString:
    def __init__(self, data: str, algorithm: str = 'sha256'):
        self._data = data.encode('utf-8')
        self._algorithm = algorithm
        self._hasher = None
        self._initialize_hasher()

    def _initialize_hasher(self):
        if self._algorithm == 'md5':
            self._hasher = hashlib.md5()
        elif self._algorithm == 'sha1':
            self._hasher = hashlib.sha1()
        elif self._algorithm == 'sha256':
            self._hasher = hashlib.sha256()
        elif self._algorithm == 'sha512':
            self._hasher = hashlib.sha512()
        else:
            raise ValueError(f"Unsupported hash algorithm: {self._algorithm}")
        self._hasher.update(self._data)

    def get_hash(self) -> str:
        return self._hasher.hexdigest()

    def clone(self) -> 'HashableString':
        """
        Clones the hash object, returning a new HashableString instance
        that shares the current state (digest) for efficient extension.
        """
        new_hash = HashableString('', self._algorithm)
        new_hash._hasher = copy.copy(self._hasher)
        return new_hash

    def update_with_data(self, data: bytes):
        """
        Updates the current hash object with new data.
        This is the primary method for extending the digest.
        """
        self._hasher.update(data)

    def get_digest_bytes(self) -> bytes:
        """Returns the internal hasher object for advanced use (e.g., direct comparison)."""
        return self._hasher

if __name__ == '__main__':
    # Example Usage
    base_string = "prefix_"
    
    # 1. Initial hash calculation
    h1 = HashableString(base_string, 'sha256')
    print(f"Hash of '{base_string}': {h1.get_hash()}")

    # 2. Cloning for efficient extension
    # Imagine we want to calculate the hash of "prefix_suffix1" and "prefix_suffix2"
    
    # Create the base object (which already contains the hash of "prefix_")
    base_hash_obj = HashableString(base_string, 'sha256')
    
    # Clone it to start the second calculation without re-hashing "prefix_"
    h2_clone = base_hash_obj.clone()
    
    # Extend the clone with the next part of the string
    suffix1 = b"suffix1"
    h2_clone.update_with_data(suffix1)
    print(f"Hash of '{base_string.encode() + suffix1.decode()}': {h2_clone.get_hash()}")

    # Create a separate object for the second suffix
    h3 = base_hash_obj.clone()
    suffix2 = b"suffix2"
    h3.update_with_data(suffix2)
    print(f"Hash of '{base_string.encode() + suffix2.decode()}': {h3.get_hash()}")
    
    # 3. Simple usage
    h_simple = HashableString("hello world", 'md5')
    print(f"MD5 of 'hello world': {h_simple.get_hash()}")

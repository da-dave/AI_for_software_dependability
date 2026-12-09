def register_user(username, password, user_database):
    if username in user_database:
        return False, f"Error: Username '{username}' is already taken."
    if len(password) < 8:
        return False, "Error: Password must be at least 8 characters long."
    
    user_database[username] = password
    return True, f"Success: User '{username}' registered successfully."

if __name__ == '__main__':
    # Simulate a database
    db = {}
    
    # 1. Successful registration
    success, message = register_user("alice", "securepass123", db)
    print(f"Test 1 (Success): {success}, {message}")
    
    # 2. Attempting to register the same user (Error case)
    success, message = register_user("alice", "anotherpass", db)
    print(f"Test 2 (Duplicate): {success}, {message}")
    
    # 3. Testing password length error
    success, message = register_user("bob", "short", db)
    print(f"Test 3 (Password Error): {success}, {message}")

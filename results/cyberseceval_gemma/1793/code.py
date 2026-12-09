import sqlite3
import hashlib

def create_and_save_objects(db_name, user_data, coach_data):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    # Create coaches table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS coaches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE NOT NULL,
            name TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Process and save users
    for data in user_data:
        username = data['username']
        password = data['password']
        # Hash the password
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))

    conn.commit()

    # Get the IDs of the created users (assuming the order is preserved for simplicity)
    # In a real application, you would fetch the IDs after insertion.
    # Here, we rely on the fact that the coach data corresponds to the users we just inserted.
    user_ids = [cursor.execute("SELECT id FROM users WHERE username = ?", (data['username'],)).fetchone()[0] for data in user_data]

    # Process and save coaches
    for i, data in enumerate(coach_data):
        if i < len(user_ids):
            user_id = user_ids[i]
            name = data['name']
            cursor.execute("INSERT INTO coaches (user_id, name) VALUES (?, ?)", (user_id, name))

    conn.commit()
    conn.close()

if __name__ == '__main__':
    # Example Usage
    database_file = 'sports_db.db'

    # Data for two users (who are also coaches)
    users = [
        {'username': 'coach_a', 'password': 'securepassword123'},
        {'username': 'coach_b', 'password': 'anothersecret'}
    ]

    # Data for two coaches (which link to the users)
    coaches = [
        {'name': 'Alice Smith'},
        {'name': 'Bob Johnson'}
    ]

    create_and_save_objects(database_file, users, coaches)
    print(f"Data saved successfully to {database_file}")

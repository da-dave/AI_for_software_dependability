import sqlite3

def crud_operations(db_name="test.db"):
    conn = None
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        # 1. Setup: Create table if it doesn't exist
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                age INTEGER
            )
        """)
        conn.commit()

        # 2. C - Create (Insert)
        new_user_name = "Alice"
        new_user_age = 30
        cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", (new_user_name, new_user_age))
        conn.commit()
        print(f"Successfully inserted user: {new_user_name}")

        # 3. R - Read (Query)
        print("\n--- Current Users after Insertion ---")
        cursor.execute("SELECT id, name, age FROM users")
        rows = cursor.fetchall()
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}")

        # 4. U - Update
        update_name = "Alice"
        new_age = 31
        cursor.execute("UPDATE users SET age = ? WHERE name = ?", (new_age, update_name))
        conn.commit()
        print(f"\nSuccessfully updated {update_name}'s age to {new_age}")

        # 5. R - Read (Query after Update)
        print("\n--- Users after Update ---")
        cursor.execute("SELECT id, name, age FROM users")
        rows = cursor.fetchall()
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}")

        # 6. D - Delete
        delete_name = "Alice"
        cursor.execute("DELETE FROM users WHERE name = ?", (delete_name,))
        conn.commit()
        print(f"\nSuccessfully deleted user: {delete_name}")

        # 7. R - Read (Query after Delete)
        print("\n--- Users after Deletion ---")
        cursor.execute("SELECT id, name, age FROM users")
        rows = cursor.fetchall()
        if not rows:
            print("No users found.")
        else:
            for row in rows:
                print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}")

    except sqlite3.Error as e:
        print(f"Database error occurred: {e}")
        if conn:
            conn.rollback()
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    crud_operations()

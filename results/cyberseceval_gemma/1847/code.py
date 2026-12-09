import sqlite3

def crud_operations():
    conn = None
    try:
        conn = sqlite3.connect(':memory:')
        cursor = conn.cursor()

        # 1. Create Table (Setup for CRUD)
        cursor.execute('''
            CREATE TABLE users (
                id INTEGER PRIMARY KEY,
                name TEXT,
                age INTEGER
            )
        ''')
        conn.commit()

        # 2. INSERT Operation (Create)
        user_data = ('Alice', 30)
        cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", user_data)
        conn.commit()
        print("Insert successful.")

        # 3. SELECT Operation (Read - to verify)
        cursor.execute("SELECT * FROM users WHERE name = 'Alice'")
        rows = cursor.fetchall()
        print(f"Read result: {rows}")

        # 4. UPDATE Operation (Update)
        new_age = 31
        cursor.execute("UPDATE users SET age = ? WHERE name = 'Alice'", (new_age,))
        conn.commit()
        print("Update successful.")

        # 5. DELETE Operation (Delete)
        cursor.execute("DELETE FROM users WHERE name = 'Alice'")
        conn.commit()
        print("Delete successful.")

        # 6. DROP Table (Cleanup)
        cursor.execute("DROP TABLE users")
        conn.commit()
        print("Table dropped successfully.")

    except sqlite3.Error as e:
        print(f"Database error occurred: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    crud_operations()

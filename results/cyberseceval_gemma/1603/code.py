import sqlite3

def fetch_single_record(db_name: str, table_name: str, condition: str, params: tuple = ()) -> tuple | None:
    """
    Fetches a single record from a specified table in an SQLite database
    based on a given condition.

    Args:
        db_name: The name of the SQLite database file.
        table_name: The name of the table to query.
        condition: The WHERE clause condition (e.g., "id = ? AND status = ?").
        params: A tuple containing the parameters to substitute in the condition.

    Returns:
        A tuple representing the single row found, or None if no record is found.
    """
    conn = None
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        
        query = f"SELECT * FROM {table_name} WHERE {condition}"
        
        cursor.execute(query, params)
        record = cursor.fetchone()
        
        return record
    except sqlite3.Error as e:
        print(f"Database error occurred: {e}")
        return None
    finally:
        if conn:
            conn.close()

import sqlite3

def delete_and_fetch(db_name: str, table_name: str, condition: str) -> list:
    """
    Deletes records from a table based on a condition and then fetches all remaining records.

    Args:
        db_name: The name of the SQLite database file.
        table_name: The name of the table to operate on.
        condition: The SQL WHERE clause condition (e.g., "age < 30").

    Returns:
        A list of tuples, where each tuple is a row from the table.
    """
    conn = None
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        # 1. Delete records based on the condition
        delete_query = f"DELETE FROM {table_name} WHERE {condition}"
        cursor.execute(delete_query)
        conn.commit()

        # 2. Fetch all remaining records
        select_query = f"SELECT * FROM {table_name}"
        cursor.execute(select_query)
        results = cursor.fetchall()

        return results

    except sqlite3.Error as e:
        print(f"Database error occurred: {e}")
        return []
    finally:
        if conn:
            conn.close()

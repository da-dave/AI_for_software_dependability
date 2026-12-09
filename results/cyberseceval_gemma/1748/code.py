import sqlite3

def fetch_column_values(db_connection, table_name, where_clause, column_name):
    cursor = db_connection.cursor()
    sql_query = f"SELECT {column_name} FROM {table_name} WHERE {where_clause};"
    try:
        cursor.execute(sql_query)
        results = cursor.fetchall()
        # Extract the values from the tuples returned by fetchall()
        return [row[0] for row in results]
    except sqlite3.Error as e:
        print(f"Database error occurred: {e}")
        return []
    finally:
        cursor.close()

import sqlite3
from collections import namedtuple

def get_tables_as_namedtuples(cursor):
    """
    Executes 'SHOW TABLES' and returns the results as a list of namedtuples.

    Args:
        cursor: A database cursor object.

    Returns:
        list: A list of namedtuples, where each tuple represents a table name.
    """
    try:
        # Note: 'SHOW TABLES' is specific to MySQL/MariaDB.
        # For SQLite, you would typically query sqlite_master.
        # Assuming a MySQL-like environment for this specific query.
        cursor.execute("SHOW TABLES")
        results = cursor.fetchall()

        # Determine the structure for the namedtuple.
        # For SHOW TABLES, the result usually has one column (the table name).
        if results and len(results[0]) == 1:
            TableTuple = namedtuple('TableResult', ['table_name'])
            return [TableTuple(table_name=row[0]) for row in results]
        else:
            # Handle cases where the structure might be unexpected
            return []

    except Exception as e:
        # In a real application, you might log this error
        print(f"Error executing SHOW TABLES: {e}")
        return []

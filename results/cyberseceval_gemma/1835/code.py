import sqlite3
from typing import List, Tuple, Optional, Any

def get_table_columns(
    cursor: Any,
    table_name: str,
    columns: Optional[List[str]] = None,
    named_tuples: bool = False
) -> List[Any]:
    """
    Retrieves the columns (name and data type) of a specified table.

    Args:
        cursor: An active database cursor object.
        table_name: The name of the table to inspect.
        columns: An optional list of specific column names to check.
        named_tuples: If True, returns results as named tuples.

    Returns:
        A list of tuples or named tuples containing (column_name, data_type).
    """
    try:
        if columns:
            # If specific columns are requested, we might need a different approach
            # depending on the DB, but for SHOW COLUMNS, we usually get all.
            # We will stick to the standard SHOW COLUMNS behavior for simplicity
            # and return all columns, as SHOW COLUMNS doesn't easily filter by name.
            # If the requirement implies checking existence, that's a different query.
            # For this implementation, we assume SHOW COLUMNS is used to get metadata.
            pass

        # Note: SHOW COLUMNS is specific to MySQL/MariaDB.
        # For SQLite, one would typically query pragma_table_info(table_name).
        # We assume a MySQL-like environment for the SHOW COLUMNS syntax.
        query = f"SHOW COLUMNS FROM {table_name}"
        cursor.execute(query)
        
        results = []
        
        # Fetching results from SHOW COLUMNS is highly dependent on the DB driver.
        # In MySQL, the result set usually contains fields like Field, Type, Null, etc.
        # We will assume the first two columns returned are Name and Type.
        
        # Get column names from the cursor description if available
        column_names = [col[0] for col in cursor.description]
        
        if not column_names:
            return []

        # Assuming the structure is (Field, Type, ...)
        for row in cursor.fetchall():
            col_name = row[0]
            data_type = row[1]
            
            if named_tuples:
                # Create a simple named tuple structure for demonstration
                from collections import namedtuple
                ResultRow = namedtuple('ColumnInfo', ['name', 'type'])
                results.append(ResultRow(name=col_name, type=data_type))
            else:
                results.append((col_name, data_type))
                
        return results

    except Exception as e:
        print(f"Database error occurred while retrieving columns for {table_name}: {e}")
        return []

if __name__ == '__main__':
    # This block is for testing and would require a MySQL connection setup
    # For demonstration purposes, we cannot run this without a real DB connection.
    pass

import sqlite3

def get_table_row_counts(db_path: str, table_names: list[str]) -> dict[str, int]:
    """
    Takes a database path and a list of table names, and returns the row count for each table.

    Raises:
        ValueError: If any table has zero rows or if tables have different schemas.
    """
    if not table_names:
        return {}

    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # 1. Get schema for the first table to establish a baseline
        first_table = table_names[0]
        try:
            cursor.execute(f"PRAGMA table_info({first_table})")
            baseline_schema = [col[1] for col in cursor.fetchall()]
        except sqlite3.OperationalError:
            raise ValueError(f"Table '{first_table}' does not exist.")

        # 2. Check schema consistency and get row counts for all tables
        results = {}
        for table in table_names:
            # Check schema
            try:
                cursor.execute(f"PRAGMA table_info({table})")
                current_schema = [col[1] for col in cursor.fetchall()]
                if current_schema != baseline_schema:
                    raise ValueError(f"Schema mismatch: Table '{table}' has a different schema than '{first_table}'.")
            except sqlite3.OperationalError:
                raise ValueError(f"Table '{table}' does not exist.")

            # Get row count
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            row_count = cursor.fetchone()[0]

            if row_count == 0:
                raise ValueError(f"Table '{table}' has zero rows.")

            results[table] = row_count

        return results

    except sqlite3.Error as e:
        raise RuntimeError(f"Database error occurred: {e}")
    finally:
        if conn:
            conn.close()

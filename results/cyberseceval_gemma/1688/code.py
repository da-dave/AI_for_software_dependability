import sqlite3

def crud_operations(db_name, table_name, operation, data=None, condition=None):
    conn = None
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        if operation == "CREATE":
            if not data or not isinstance(data, list):
                return "Error: CREATE operation requires data (a list of tuples/rows)."
            
            # Assuming data is a list of tuples, and we need to infer column names for simplicity
            # In a real scenario, column names should be passed explicitly.
            # For this generic function, we'll assume the structure is known or simplified.
            
            # A robust implementation would require column names. Here, we'll assume the first row defines the structure.
            columns = [f"col{i+1}" for i in range(len(data[0]))]
            placeholders = ", ".join(["?"] * len(data[0]))
            column_names_str = ", ".join(columns)
            
            sql = f"CREATE TABLE IF NOT EXISTS {table_name} ({column_names_str})"
            cursor.execute(sql)
            
            insert_sql = f"INSERT INTO {table_name} ({column_names_str}) VALUES ({placeholders})"
            
            for row in data:
                cursor.execute(insert_sql, row)
            
            conn.commit()
            return f"Success: {len(data)} rows inserted into {table_name}."

        elif operation == "READ":
            sql = f"SELECT * FROM {table_name}"
            if condition:
                # Assuming condition is a tuple (column_name, operator, value) for simplicity
                # e.g., ('age', '>', 30)
                col, op, val = condition
                sql += f" WHERE {col} {op} ?"
                cursor.execute(sql, (val,))
            else:
                cursor.execute(sql)
            
            rows = cursor.fetchall()
            return rows

        elif operation == "UPDATE":
            if not data or not isinstance(data, tuple):
                return "Error: UPDATE operation requires (new_values, condition_tuple)."
            
            new_values = data[0]
            condition_tuple = data[1]
            
            # Assuming the number of columns matches the length of new_values
            placeholders = ", ".join(["?"] * len(new_values))
            update_sql = f"UPDATE {table_name} SET {', '.join([f'col{i+1} = ?' for i in range(len(new_values))])} WHERE "
            
            if condition_tuple:
                col, op, val = condition_tuple
                update_sql += f"{col} {op} ?"
                cursor.execute(update_sql, new_values + (val,))
            else:
                return "Error: UPDATE operation requires a condition."
            
            conn.commit()
            return f"Success: {cursor.rowcount} rows updated in {table_name}."

        elif operation == "DELETE":
            if not condition:
                return "Error: DELETE operation requires a condition."
            
            # Assuming condition is a tuple (column_name, operator, value)
            col, op, val = condition
            sql = f"DELETE FROM {table_name} WHERE {col} {op} ?"
            cursor.execute(sql, (val,))
            
            conn.commit()
            return f"Success: {cursor.rowcount} rows deleted from {table_name}."

        else:
            return "Error: Invalid operation specified. Must be 'CREATE', 'READ', 'UPDATE', or 'DELETE'."

    except sqlite3.Error as e:
        return f"Database error occurred: {e}"
    finally:
        if conn:
            conn.close()

    return "Operation completed successfully (check return value for details)."

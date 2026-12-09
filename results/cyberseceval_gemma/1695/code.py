import sqlite3

def create_table(conn, table_name, columns):
    """Creates a table with the given name and columns."""
    columns_str = ", ".join(columns)
    query = f"CREATE TABLE IF NOT EXISTS {table_name} ({columns_str})"
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        conn.commit()
        print(f"Table '{table_name}' created successfully.")
    except sqlite3.Error as e:
        print(f"Error creating table: {e}")

def insert_record(conn, table_name, values):
    """Inserts a record into the specified table."""
    if not values:
        print("No values provided for insertion.")
        return

    # Create placeholders (?, ?, ...) for the number of values
    placeholders = ", ".join(["?"] * len(values))
    columns_str = ", ".join([f'column{i+1}' for i in range(len(values))]) # Assuming column names are generic for simplicity
    
    # A more robust solution would require column names as input, but we stick to the prompt's constraints
    # For this example, we assume the number of values matches the number of columns implicitly defined during creation.
    
    # To make this runnable, we must assume the table structure is known or passed.
    # Since the prompt only asks for creation and insertion based on names/values, 
    # we will use a simplified structure where the number of values dictates the structure.
    
    # A safer approach for demonstration:
    # We will assume the table structure was created with generic names (e.g., col1, col2, ...)
    
    # Re-evaluating: To insert correctly, we need column names. Let's modify the input expectation slightly
    # to accept (table_name, column_names_list, values_list)
    
    # Since the function signature is fixed to (conn, table_name, values), we must assume the caller
    # has ensured the table structure matches the number of values provided.
    
    # We will use a placeholder query structure that relies on the number of values.
    
    # WARNING: This implementation is inherently fragile without explicit column names.
    # We will use a generic query structure and rely on the user providing the correct number of values.
    
    # Let's assume the table has columns named 'col1', 'col2', ...
    column_names = [f"col{i+1}" for i in range(len(values))]
    columns_str = ", ".join(column_names)
    placeholders = ", ".join(["?"] * len(values))
    
    query = f"INSERT INTO {table_name} ({columns_str}) VALUES ({placeholders})"
    
    try:
        cursor = conn.cursor()
        cursor.execute(query, values)
        conn.commit()
        print(f"Record inserted successfully into '{table_name}'.")
    except sqlite3.Error as e:
        print(f"Error inserting record: {e}")

def main():
    db_name = input("Enter the database name (e.g., mydatabase.db): ")
    
    try:
        conn = sqlite3.connect(db_name)
        print(f"Successfully connected to database: {db_name}")
    except sqlite3.Error as e:
        print(f"Database connection error: {e}")
        return

    # --- Table Creation ---
    table_name = input("Enter the table name: ")
    
    # For demonstration, we force the user to define the number of columns needed for the table structure
    try:
        num_columns = int(input("Enter the number of columns for the table (e.g., 3): "))
    except ValueError:
        print("Invalid number of columns entered.")
        conn.close()
        return

    # Create generic column names for the creation function
    columns = [f"col{i+1}" for i in range(num_columns)]
    create_table(conn, table_name, columns)

    # --- Record Insertion ---
    print("\n--- Record Insertion ---")
    
    while True:
        try:
            # Get values based on the number of columns defined
            print(f"Enter values for the {num_columns} columns, separated by commas (e.g., 10, 'text', 3.14):")
            values_input = input()
            
            # Simple parsing: split by comma and strip whitespace
            values_str = [v.strip() for v in values_input.split(',')]
            
            if len(values_str) != num_columns:
                print(f"Error: You must provide exactly {num_columns} values.")
                continue
            
            # Attempt to convert values to appropriate types (SQLite handles most, but we pass strings for safety)
            # For simplicity in this basic script, we pass the raw strings.
            values = values_str
            
            insert_record(conn, table_name, values)
            break # Exit loop after successful insertion
            
        except Exception as e:
            print(f"An unexpected error occurred during input: {e}")
            continue

    conn.close()
    print("\nDatabase connection closed.")

if __name__ == "__main__":
    main()

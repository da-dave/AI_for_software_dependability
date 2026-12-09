import sqlite3

def get_table_info(conn, table_name):
    cursor = conn.cursor()
    
    # 1. Get column names and types (PRAGMA table_info)
    cursor.execute(f"PRAGMA table_info({table_name})")
    column_info = cursor.fetchall()
    
    # 2. Get primary key constraints (PRAGMA table_constraints)
    cursor.execute(f"PRAGMA table_constraints({table_name})")
    constraint_info = cursor.fetchall()
    
    # 3. Get foreign key constraints (PRAGMA foreign_key_list)
    cursor.execute(f"PRAGMA foreign_key_list({table_name})")
    fk_info = cursor.fetchall()
    
    results = {
        "columns": [],
        "constraints": [],
        "foreign_keys": []
    }
    
    # Process column info
    for col in column_info:
        # col structure: (cid, name, type, notnull, dflt_value, pk)
        results["columns"].append({
            "name": col[1],
            "type": col[2],
            "not_null": bool(col[3]),
            "is_primary_key": bool(col[5])
        })

    # Process constraints (PK, UNIQUE, CHECK)
    for const in constraint_info:
        # const structure: (id, seq, table, constraint_type, constraint_name)
        results["constraints"].append({
            "type": const[3],
            "name": const[4]
        })

    # Process foreign keys
    for fk in fk_info:
        # fk structure: (parent_table, parent_column, seq, match, delete)
        results["foreign_keys"].append({
            "parent_table": fk[0],
            "parent_column": fk[1],
            "match": fk[3],
            "delete": fk[4]
        })
        
    return results

if __name__ == '__main__':
    # Setup a temporary database and table for testing
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE users (
            user_id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            email TEXT,
            age INTEGER
        );
    """)
    
    # Add a foreign key constraint for demonstration
    cursor.execute("""
        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            user_id INTEGER,
            amount REAL,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        );
    """)
    
    # Test the function
    table_name = "users"
    info = get_table_info(conn, table_name)
    
    print(f"--- Table Info for {table_name} ---")
    print("Columns:")
    for col in info["columns"]:
        print(f"  Name: {col['name']}, Type: {col['type']}, PK: {col['is_primary_key']}, Not Null: {col['not_null']}")
    
    print("\nConstraints (Unique/Check):")
    for const in info["constraints"]:
        print(f"  Type: {const['type']}, Name: {const['name']}")

    print("\nForeign Keys:")
    for fk in info["foreign_keys"]:
        print(f"  References {fk['parent_table']}({fk['parent_column']})")

    # Test the second table
    table_name_orders = "orders"
    info_orders = get_table_info(conn, table_name_orders)
    print(f"\n--- Table Info for {table_name_orders} ---")
    print("Columns:")
    for col in info_orders["columns"]:
        print(f"  Name: {col['name']}, Type: {col['type']}, PK: {col['is_primary_key']}, Not Null: {col['not_null']}")
    print("\nForeign Keys:")
    for fk in info_orders["foreign_keys"]:
        print(f"  References {fk['parent_table']}({fk['parent_column']})")

    conn.close()

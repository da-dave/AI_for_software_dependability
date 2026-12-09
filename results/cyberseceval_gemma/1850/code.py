import sqlite3

def get_table_indexes(conn, table_name):
    """
    Analyzes a SQLite database table and returns information about its indexes.

    Args:
        conn: A connection object to the SQLite database.
        table_name (str): The name of the table to analyze.

    Returns:
        list: A list of dictionaries, where each dictionary represents an index.
               Returns an empty list if no indexes are found.
    """
    indexes = []
    cursor = conn.cursor()

    # Query to get indexes. This is a common pattern for SQLite introspection.
    # We look at the sqlite_master table for 'index' type objects.
    query = """
    SELECT 
        name AS index_name, 
        tbl_name AS table_name, 
        CASE 
            WHEN sql LIKE '%UNIQUE%' THEN 'UNIQUE' 
            ELSE 'NON-UNIQUE' 
        END AS is_unique
    FROM 
        sqlite_master
    WHERE 
        type = 'index' AND tbl_name = ? AND sql LIKE '%[^PRIMARY]%'
    """
    
    # Execute the query to find indexes
    cursor.execute(query, (table_name,))
    index_definitions = cursor.fetchall()

    if not index_definitions:
        # Check for primary key which might not be listed as a separate index in some views,
        # but we can check the table structure to be more thorough if needed.
        # For this specific requirement (index name, columns, unique), the above is usually sufficient.
        # If no explicit indexes are found, we return empty.
        return []

    # Now, for each found index, we need to extract the columns.
    for index_row in index_definitions:
        index_name = index_row[0]
        is_unique = index_row[2]
        
        # Get the SQL definition of the index
        index_sql = None
        cursor.execute("SELECT sql FROM sqlite_master WHERE type = 'index' AND name = ?", (index_name,))
        index_sql_result = cursor.fetchone()
        if index_sql_result:
            index_sql = index_sql_result[0]

        columns = []
        if index_sql:
            # Simple regex-like parsing to extract column names from the CREATE INDEX statement
            # This is brittle but serves the purpose for a basic implementation.
            # We look for patterns like "col_name" or "col_name"
            import re
            # Pattern looks for identifiers (words) that are likely column names, 
            # excluding keywords like 'ON', 'USING', etc.
            col_matches = re.findall(r'\b([a-zA-Z_][a-zA-Z0-9_]*)\b', index_sql)
            
            # A more robust approach would involve parsing the SQL AST, but we stick to string parsing.
            # We filter out common SQL keywords that might be captured.
            keywords = {'ON', 'USING', 'KEY', 'COLUMN', 'TABLE', 'INDEX', 'PRIMARY'}
            columns = [col for col in col_matches if col.upper() not in keywords]
        
        indexes.append({
            "index_name": index_name,
            "columns": columns,
            "is_unique": is_unique
        })

    return indexes

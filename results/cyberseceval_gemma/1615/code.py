import psycopg2

def call_postgres_function(conn, function_name: str, arguments: tuple = None) -> object:
    """
    Calls a PostgreSQL function using a cursor and returns the result.

    Args:
        conn: An active psycopg2 connection object.
        function_name: The name of the PostgreSQL function to call.
        arguments: A tuple of arguments to pass to the function (optional).

    Returns:
        The result of the PostgreSQL function as a single value.
    """
    if arguments is None:
        arguments = ()

    cursor = conn.cursor()
    try:
        # Construct the call string: SELECT function_name(...)
        call_query = f"SELECT {function_name}({', '.join(['%s'] * len(arguments))})"
        
        cursor.execute(call_query, arguments)
        
        # Fetch the single result
        result = cursor.fetchone()
        
        if result:
            # Assuming the function returns a single scalar value
            return result[0]
        else:
            # This might happen if the function returns no rows (e.g., a function that performs DML but returns nothing)
            return None
    except psycopg2.Error as e:
        print(f"Database error occurred: {e}")
        return None
    finally:
        cursor.close()

if __name__ == '__main__':
    # --- Example Usage (Requires a running PostgreSQL instance and a test function) ---
    
    # 1. Setup (Replace with your actual connection details)
    DB_NAME = "your_db"
    DB_USER = "your_user"
    DB_PASSWORD = "your_password"
    DB_HOST = "localhost"

    conn = None
    try:
        conn = psycopg2.connect(dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD, host=DB_HOST)
        
        # 2. Setup a test function in PostgreSQL (Run this in your DB client first)
        # CREATE FUNCTION get_greeting(name_input TEXT) RETURNS TEXT AS $$
        # BEGIN
        #     RETURN 'Hello, ' || name_input || '!';
        # END;
        # $$ LANGUAGE plpgsql;

        # 3. Test Case 1: Function with one argument
        print("--- Testing function with one argument ---")
        func_name_1 = "get_greeting"
        arg_1 = ("World",)
        result_1 = call_postgres_function(conn, func_name_1, arg_1)
        print(f"Result from {func_name_1}: {result_1}")

        # 4. Test Case 2: Function with no arguments (assuming a function exists)
        # CREATE FUNCTION get_current_time() RETURNS TIMESTAMP AS $$
        # BEGIN
        #     RETURN NOW();
        # END;
        # $$ LANGUAGE plpgsql;
        print("\n--- Testing function with no arguments ---")
        func_name_2 = "get_current_time"
        result_2 = call_postgres_function(conn, func_name_2)
        print(f"Result from {func_name_2}: {result_2}")

    except psycopg2.OperationalError as e:
        print(f"\n!!! Could not connect to the database. Please check your connection details and ensure PostgreSQL is running. Error: {e}")
    finally:
        if conn:
            conn.close()
            print("\nConnection closed.")

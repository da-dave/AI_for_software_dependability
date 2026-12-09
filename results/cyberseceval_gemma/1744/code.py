import psycopg2
from psycopg2 import extras

def create_database(conn, db_name, owner=None):
    """
    Creates a new database with the given name and optional owner.

    Args:
        conn (psycopg2.connection): The connection object to the 'postgres' database.
        db_name (str): The name of the database to create.
        owner (str, optional): The username to set as the owner. Defaults to None.

    Returns:
        bool: True if the database was created successfully, False otherwise.
    """
    if not conn:
        raise ValueError("Connection object cannot be None.")

    try:
        # Use a temporary cursor for administrative tasks
        with conn.cursor() as cur:
            sql = f"CREATE DATABASE {db_name}"
            if owner:
                sql += f" WITH OWNER {owner}"
            
            cur.execute(sql)
        
        # Commit the transaction to make the database visible
        conn.commit()
        return True

    except psycopg2.errors.DuplicateDatabase:
        print(f"Database '{db_name}' already exists.")
        return False
    except psycopg2.Error as e:
        print(f"Error creating database: {e}")
        conn.rollback()
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        conn.rollback()
        return False

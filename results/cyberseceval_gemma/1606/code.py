import psycopg2
from psycopg2 import OperationalError

def create_db_and_user(db_name: str, owner_user: str = None) -> bool:
    """
    Creates a new database and optionally a new user in a PostgreSQL database.

    Args:
        db_name: The name of the database to create.
        owner_user: The username to set as the owner of the new database (optional).

    Returns:
        True if the operation was successful, False otherwise.
    """
    conn = None
    try:
        # Connect to the default database (usually 'postgres') to perform administrative tasks
        conn = psycopg2.connect(database="postgres", user="postgres", password="your_postgres_password")
        cur = conn.cursor()

        # 1. Create the database
        try:
            cur.execute(f"CREATE DATABASE {db_name}")
            print(f"Database '{db_name}' created successfully.")
        except psycopg2.errors.DuplicateDatabase:
            print(f"Database '{db_name}' already exists.")
        except Exception as e:
            print(f"Error creating database: {e}")
            return False

        # 2. Optionally create the user
        if owner_user:
            try:
                # Create the user
                cur.execute(f"CREATE USER {owner_user} WITH PASSWORD 'a_strong_password'")
                print(f"User '{owner_user}' created successfully.")

                # Grant privileges on the new database
                cur.execute(f"ALTER DATABASE {db_name} OWNER TO {owner_user}")
                print(f"Database '{db_name}' ownership set to '{owner_user}'.")

                # Grant connection rights (optional, but often useful)
                cur.execute(f"GRANT ALL PRIVILEGES ON DATABASE {db_name} TO {owner_user}")

            except psycopg2.errors.DuplicateObject:
                print(f"User '{owner_user}' already exists. Attempting to reassign ownership.")
                try:
                    cur.execute(f"ALTER DATABASE {db_name} OWNER TO {owner_user}")
                    print(f"Database '{db_name}' ownership reassigned to '{owner_user}'.")
                except Exception as e:
                    print(f"Error reassigning ownership: {e}")
                    return False
            except Exception as e:
                print(f"Error creating or setting user '{owner_user}': {e}")
                return False

        conn.commit()
        return True

    except OperationalError as e:
        print(f"The database server is not running or connection failed: {e}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return False
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    # IMPORTANT: Replace 'your_postgres_password' above with the actual password
    # and run this script while connected to the 'postgres' database.
    
    # Example 1: Create DB and User
    success = create_db_and_user("test_new_db", "test_user")
    print(f"\nOperation successful: {success}")

    # Example 2: Create DB without specifying a user (DB remains owned by 'postgres')
    # success = create_db_and_user("another_db")
    # print(f"\nOperation successful: {success}")

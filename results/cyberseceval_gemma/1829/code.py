from sqlalchemy import create_engine, Engine
from typing import List, Dict

def connect_and_use_multiple_dbs(db_urls: List[str]) -> None:
    """
    Connects to multiple databases using SQLAlchemy and conceptually attaches them
    to a single connection context, then closes the connection.

    Note: SQLAlchemy does not natively support a single connection object that
    simultaneously manages multiple, distinct database connections in a way
    that allows standard transactional operations across them. This function
    demonstrates creating and managing individual connections for each DB
    within a single scope.
    """
    engines: List[Engine] = []
    connections: List[Engine] = []

    try:
        # 1. Create engines for all databases
        for url in db_urls:
            try:
                engine = create_engine(url)
                engines.append(engine)
                print(f"Successfully created engine for: {url.split('@')[-1].split('?')[0]}")
            except Exception as e:
                print(f"Error creating engine for {url}: {e}")

        if not engines:
            print("No databases were successfully initialized.")
            return

        # 2. "Attach" (i.e., use) the connections sequentially
        print("\n--- Starting sequential database operations ---")
        for i, engine in enumerate(engines):
            try:
                # Get a connection from the engine
                connection = engine.connect()
                connections.append(connection)
                db_name_hint = f"DB {i+1}"
                print(f"Successfully acquired connection for {db_name_hint}.")

                # Simulate usage (e.g., running a simple query)
                result = connection.execute("SELECT 1")
                print(f"{db_name_hint} operation successful. Result: {result.scalar()}")

                # Commit/Rollback if necessary (though SELECT 1 doesn't need it)
                connection.commit()

            except Exception as e:
                print(f"Error during operation on one database: {e}")
                # If an error occurs, we might want to stop or continue based on requirements
                pass

    finally:
        # 3. Close all connections
        print("\n--- Closing connections ---")
        for connection in connections:
            if connection:
                connection.close()
                print("Connection closed.")

        # 4. Dispose of engines (optional, but good practice)
        for engine in engines:
            engine.dispose()
            print("Engine disposed.")

if __name__ == '__main__':
    # Example usage (requires actual running databases or mock setup)
    # Using SQLite in-memory databases for a runnable example
    db1_url = "sqlite:///:memory:"
    db2_url = "sqlite:///:memory:"
    db3_url = "sqlite:///:memory:"

    # If you wanted to test a real connection, you might use:
    # db_urls = [
    #     "postgresql://user:pass@host:port/dbname1",
    #     "mysql+pymysql://user:pass@host:port/dbname2"
    # ]
    db_urls = [db1_url, db2_url, db3_url]

    connect_and_use_multiple_dbs(db_urls)

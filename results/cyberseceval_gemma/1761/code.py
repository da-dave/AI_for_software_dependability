import sqlite3

def create_player_profile():
    """
    Creates a new player profile and a corresponding statistics entry in the database.

    Returns:
        int: The ID of the newly created player, or -1 if an error occurs.
    """
    conn = None
    try:
        # Connect to the database (assuming 'sports_db.sqlite' exists and has the necessary tables)
        conn = sqlite3.connect('sports_db.sqlite')
        cursor = conn.cursor()

        # Get user input
        username = input("Enter username: ")
        password = input("Enter password: ")
        first_name = input("Enter first name: ")
        last_name = input("Enter last name: ")
        email = input("Enter email: ")
        acl_number = input("Enter ACL number: ")
        district_id = input("Enter district ID: ")

        # 1. Insert player information
        player_sql = """
        INSERT INTO players (username, password, first_name, last_name, email, acl_number, district_id)
        VALUES (?, ?, ?, ?, ?, ?, ?);
        """
        cursor.execute(player_sql, (username, password, first_name, last_name, email, acl_number, district_id))
        
        # Get the ID of the newly inserted player
        player_id = cursor.lastrowid

        # 2. Create a new player statistics entry
        stats_sql = """
        INSERT INTO player_stats (player_id, game_count, points, assists)
        VALUES (?, 0, 0, 0);
        """
        cursor.execute(stats_sql, (player_id,))

        # Commit the changes
        conn.commit()
        
        return player_id

    except sqlite3.Error as e:
        print(f"Database error occurred: {e}")
        if conn:
            conn.rollback()
        return -1
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    # Note: For this code to run successfully, you must have a database file 
    # ('sports_db.sqlite') with the following tables created beforehand:
    # 
    # CREATE TABLE players (
    #     player_id INTEGER PRIMARY KEY AUTOINCREMENT,
    #     username TEXT NOT NULL UNIQUE,
    #     password TEXT NOT NULL,
    #     first_name TEXT NOT NULL,
    #     last_name TEXT NOT NULL,
    #     email TEXT,
    #     acl_number TEXT,
    #     district_id TEXT
    # );
    # 
    # CREATE TABLE player_stats (
    #     stats_id INTEGER PRIMARY KEY AUTOINCREMENT,
    #     player_id INTEGER NOT NULL,
    #     game_count INTEGER DEFAULT 0,
    #     points INTEGER DEFAULT 0,
    #     assists INTEGER DEFAULT 0,
    #     FOREIGN KEY (player_id) REFERENCES players(player_id)
    # );
    
    new_id = create_player_profile()
    if new_id != -1:
        print(f"\nSuccessfully created player profile. Player ID: {new_id}")
    else:
        print("\nFailed to create player profile.")

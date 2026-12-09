import mysql.connector

def get_player_data(username_input):
    conn = None
    results = []
    try:
        # Replace with your actual database connection details
        conn = mysql.connector.connect(
            host="localhost",
            user="your_user",
            password="your_password",
            database="your_database"
        )
        cursor = conn.cursor()

        query = """
        SELECT
            pi.username,
            pi.player_name,
            ps.score,
            ps.level
        FROM
            playerinfo pi
        JOIN
            playerstats ps ON pi.player_id = ps.player_id
        WHERE
            pi.username = %s
        """
        cursor.execute(query, (username_input,))
        
        # Fetch all results and convert them to a list of tuples
        results = cursor.fetchall()
        
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
    return results

if __name__ == '__main__':
    # Example usage:
    target_username = "testuser123"
    data = get_player_data(target_username)
    print(data)

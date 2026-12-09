import mysql.connector
from datetime import datetime

def update_user_and_problems(user_data: dict, problem_records: list, db_config: dict) -> bool:
    """
    Updates user information (score, solved problems, last solved date)
    and individual problem statistics in a MySQL database.

    Args:
        user_data: Dictionary containing user details (e.g., 'user_id', 'new_score').
        problem_records: List of dictionaries, each containing problem details
                         (e.g., {'problem_id': 101, 'solved_at': datetime.now()}).
        db_config: Dictionary containing database connection parameters.

    Returns:
        True if all updates were successful, False otherwise.
    """
    conn = None
    try:
        # Connect to the database
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        # 1. Update User Information
        user_id = user_data.get('user_id')
        new_score = user_data.get('new_score')
        
        if not user_id or new_score is None:
            print("Error: Missing user_id or new_score in user_data.")
            return False

        # Assuming the user table has 'user_id', 'score', and 'last_solved_date'
        user_update_query = """
        UPDATE users 
        SET score = %s, last_solved_date = CURDATE()
        WHERE user_id = %s
        """
        cursor.execute(user_update_query, (new_score, user_id))

        # 2. Update Problem Statistics
        problem_updates = []
        for record in problem_records:
            problem_id = record.get('problem_id')
            if problem_id is not None:
                # Assuming the problems table has 'problem_id', 'solved_count', and 'last_solved_date'
                problem_update_query = """
                UPDATE problems 
                SET solved_count = solved_count + 1, last_solved_date = CURDATE()
                WHERE problem_id = %s
                """
                problem_updates.append((problem_id, problem_update_query))

        # Execute all problem updates
        for problem_id, query in problem_updates:
            cursor.execute(query, (problem_id,))

        # Commit the transaction
        conn.commit()
        print("Database update successful.")
        return True

    except mysql.connector.Error as err:
        print(f"Database error occurred: {err}")
        if conn:
            conn.rollback()
        return False
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
            print("Database connection closed.")

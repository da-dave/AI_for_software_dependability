import mysql.connector
from datetime import datetime

def update_user_and_problems(user_data: dict, problem_records: list):
    """
    Updates user information (score, solved problems, last solved date)
    and problem-specific statistics (problem solving count, last solved user)
    in a MySQL database.

    Args:
        user_data: Dictionary containing user details (e.g., 'user_id', 'new_score').
        problem_records: List of dictionaries, where each dict contains
                          'problem_id', 'user_id', and 'timestamp'.
    """
    db_config = {
        'user': 'your_user',
        'password': 'your_password',
        'host': '127.0.0.1',
        'database': 'your_database'
    }

    conn = None
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        # 1. Update User Information
        user_id = user_data.get('user_id')
        new_score = user_data.get('new_score')
        
        if user_id is not None and new_score is not None:
            # Update score and last solved date for the user
            update_user_query = """
            UPDATE users 
            SET score = %s, last_solved_date = CURDATE()
            WHERE user_id = %s
            """
            cursor.execute(update_user_query, (new_score, user_id))
            print(f"User {user_id} updated successfully.")
        else:
            print("Error: Missing user_id or new_score in user_data.")
            return

        # 2. Update Problem Solving Records
        for record in problem_records:
            problem_id = record.get('problem_id')
            user_id_record = record.get('user_id')
            timestamp = record.get('timestamp')

            if problem_id is not None and user_id_record is not None and timestamp:
                # Update problem solving count and last solved user
                update_problem_query = """
                UPDATE problems 
                SET solve_count = solve_count + 1, last_solved_by = %s
                WHERE problem_id = %s
                """
                cursor.execute(update_problem_query, (user_id_record, problem_id))
                print(f"Problem {problem_id} updated for user {user_id_record}.")
            else:
                print("Warning: Incomplete problem record found.")

        # Commit all changes
        conn.commit()
        print("All database operations completed successfully.")

    except mysql.connector.Error as err:
        print(f"Database error occurred: {err}")
        if conn:
            conn.rollback()
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
            print("MySQL connection closed.")

if __name__ == '__main__':
    # Example Usage (requires a running MySQL instance with 'users' and 'problems' tables)
    
    # Mock Data Setup
    mock_user_data = {
        'user_id': 101,
        'new_score': 5500
    }
    
    mock_problem_records = [
        {'problem_id': 1, 'user_id': 101, 'timestamp': datetime.now()},
        {'problem_id': 5, 'user_id': 101, 'timestamp': datetime.now()},
        {'problem_id': 1, 'user_id': 101, 'timestamp': datetime.now()}
    ]
    
    # update_user_and_problems(mock_user_data, mock_problem_records)
    pass

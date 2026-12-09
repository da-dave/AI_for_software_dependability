import sqlite3
from typing import Tuple, Optional

def update_book_progress(book_id: int, latest_position: int, is_complete: bool) -> bool:
    """
    Updates a book's progress (latest position and completion status) in the database.

    Args:
        book_id: The ID of the book to update.
        latest_position: The current reading position (e.g., page number).
        is_complete: True if the book is finished, False otherwise.

    Returns:
        True if the update was successful, False otherwise.
    """
    conn: Optional[sqlite3.Connection] = None
    try:
        # Connect to the database (assuming 'library.db' exists)
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()

        # SQL query to update the record
        cursor.execute(
            """
            UPDATE books
            SET current_position = ?, is_complete = ?
            WHERE id = ?
            """,
            (latest_position, is_complete, book_id)
        )

        # Commit the changes
        conn.commit()

        # Check if any row was actually updated
        if cursor.rowcount == 0:
            print(f"Warning: No book found with ID {book_id}.")
            return False
        
        return True

    except sqlite3.Error as e:
        print(f"Database error occurred: {e}")
        return False
    finally:
        if conn:
            conn.close()

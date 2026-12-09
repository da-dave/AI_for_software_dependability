import mysql.connector
import tkinter as tk

def destroy_current_window():
    """Destroys the current Tkinter window."""
    root = tk.Tk()
    root.withdraw()
    root.destroy()

def go_to_HomePage(username):
    """Placeholder for navigating to the home page."""
    print(f"Navigating to Home Page for user: {username}")
    # In a real application, this would change the UI state or open a new window.

def authenticate_user(host, user, password, db, entry_user, entry_pass):
    """
    Authenticates a user against a MySQL database.
    If successful, retrieves user details, destroys the current window,
    and calls go_to_HomePage.
    """
    conn = None
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=db
        )
        cursor = conn.cursor()

        query = "SELECT firstname, lastname, username FROM playerinfo WHERE username = %s AND password = %s"
        cursor.execute(query, (entry_user.get(), entry_pass.get()))
        result = cursor.fetchone()

        if result:
            firstname, lastname, username = result
            
            # Destroy the current window
            destroy_current_window()
            
            # Navigate to the home page
            go_to_HomePage(username)
            return True
        else:
            # Credentials do not match, do not destroy the window
            return False

    except mysql.connector.Error as err:
        print(f"Database error: {err}")
        return False
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

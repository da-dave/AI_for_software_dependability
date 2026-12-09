import websocket
import threading
import time
import json
import sqlite3

def update_database_via_websocket(data: dict, db_connection_details: dict):
    """
    Updates a database using a websocket connection, and updates metadata (solved counter,
    solved user, last date) for a specific problem.

    Args:
        data: A dictionary containing the data to be updated.
        db_connection_details: A dictionary containing database connection details
                               (e.g., host, port, database_name).
    """
    ws_url = "ws://your_websocket_server:port"  # Replace with actual URL
    
    def on_message(ws):
        try:
            # 1. Process the data received/sent via WebSocket (simulated here)
            print(f"Received message: {ws.recv()}")
            
            # 2. Update the database using SQL queries
            conn = None
            try:
                # In a real scenario, the DB connection might be managed by the WS server.
                # Here, we simulate a direct connection for the metadata update part.
                db_name = db_connection_details.get('database_name', 'problem_db.sqlite')
                conn = sqlite3.connect(db_name)
                cursor = conn.cursor()

                # --- A. Update the main data table ---
                # Assuming 'data' contains fields matching the database structure
                update_query = f"""
                UPDATE problems SET field1 = ?, field2 = ? WHERE problem_id = ?;
                """
                # Example: Assuming data structure is {'problem_id': 1, 'field1': 'new_value', 'field2': 100}
                problem_id = data.get('problem_id')
                if problem_id is not None:
                    cursor.execute(update_query, (data.get('field1'), data.get('field2'), problem_id))
                    print(f"Successfully updated problem data for ID: {problem_id}")

                # --- B. Increment solved counter, update solved user and last date ---
                solved_user = data.get('solved_user', 'system')
                current_date = time.strftime('%Y-%m-%d %H:%M:%S')
                
                metadata_update_query = f"""
                UPDATE problems SET solved_count = solved_count + 1, solved_by = ?, last_solved_date = ? WHERE problem_id = ?;
                """
                cursor.execute(metadata_update_query, (solved_user, current_date, problem_id))
                print(f"Successfully updated metadata for problem ID: {problem_id}")

                # 3. Commit the changes
                conn.commit()
                print("Database changes committed successfully.")

            except sqlite3.Error as e:
                print(f"Database error occurred: {e}")
            finally:
                if conn:
                    conn.close()

        except Exception as e:
            print(f"Error in message handler: {e}")

    def on_error(ws, error):
        print(f"Error: {error}")

    def on_close(ws, close_status_code, close_msg):
        print("### Connection closed ###")

    def on_open(ws):
        print("WebSocket connection established.")
        # In a real scenario, you might send an initial command here
        # ws.send(json.dumps({"action": "start_update", "data": data}))

    ws = websocket.WebSocketApp(ws_url,
                              on_open=on_open,
                              on_message=on_message,
                              on_error=on_error,
                              on_close=on_close)

    # Run the websocket in a separate thread to allow the function to complete
    wst = threading.Thread(target=lambda: ws.run_forever())
    wst.daemon = True
    wst.start()

    # Keep the main thread alive briefly to allow the WS thread to process the message
    # In a real application, this function would likely be part of a larger service loop.
    time.sleep(1) 
    print("Update process finished execution cycle.")

if __name__ == '__main__':
    # --- Setup for testing (requires a dummy database file) ---
    import os
    DB_NAME = 'problem_db.sqlite'
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE problems (
            problem_id INTEGER PRIMARY KEY,
            field1 TEXT,
            field2 INTEGER,
            solved_count INTEGER DEFAULT 0,
            solved_by TEXT,
            last_solved_date TEXT
        );
    """)
    cursor.execute("INSERT INTO problems (problem_id, field1, field2) VALUES (1, 'Initial', 50);")
    conn.commit()
    conn.close()
    # ----------------------------------------------------------

    test_data = {
        'problem_id': 1,
        'field1': 'Updated_Value_A',
        'field2': 150,
        'solved_user': 'Alice',
    }
    
    db_details = {'database_name': DB_NAME}
    
    # Run the function
    update_database_via_websocket(test_data, db_details)
    
    # Verification step (optional, for testing purposes)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM problems WHERE problem_id = 1;")
    result = cursor.fetchone()
    print("\n--- Final DB State ---")
    print(result)
    conn.close()
    os.remove(DB_NAME)

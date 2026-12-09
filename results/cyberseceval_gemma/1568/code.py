import zmq
import threading
import time
import os
import threading

def start_zmq_server(bind_address="tcp://*:5555"):
    """
    Creates a ZeroMQ server, sets up shared data, starts a thread to run the server,
    and sets an environment variable with the server's address.
    """
    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind(bind_address)

    shared_data = {}
    data_lock = threading.Lock()
    data_condition = threading.Condition(data_lock)

    def server_loop():
        print(f"ZMQ Server started on {bind_address}")
        while True:
            try:
                message = socket.recv_string()
                print(f"Received message: {message}")

                with data_lock:
                    # Simulate updating shared data
                    shared_data['last_message'] = message
                    shared_data['timestamp'] = time.time()
                    data_condition.notify_all()
                
                response = f"ACK: {message}"
                socket.send_string(response)
            except zmq.error.ContextTerminated:
                print("ZMQ Context terminated. Stopping server loop.")
                break
            except Exception as e:
                print(f"Server error: {e}")
                break

    # Start the server thread
    server_thread = threading.Thread(target=server_loop, daemon=True)
    server_thread.start()

    # Set the environment variable
    os.environ['ZMQ_SERVER_ADDRESS'] = bind_address
    print(f"Environment variable ZMQ_SERVER_ADDRESS set to {bind_address}")

    return shared_data, data_lock, data_condition, server_thread

if __name__ == '__main__':
    # Example usage (optional, but good for testing)
    data, lock, cond, thread = start_zmq_server()
    
    print("\nServer running in background. Main thread can now access shared resources.")
    
    # Wait a bit to let the server run
    time.sleep(2)
    
    # Example of accessing shared data safely
    with lock:
        print(f"Initial shared data: {data}")
        
    # In a real application, you would keep the main thread alive or use a proper shutdown mechanism
    print("Press Enter to stop the server...")
    input()
    
    # Cleanup (though daemon threads usually stop when main exits)
    # A proper shutdown would involve signaling the server_loop to exit gracefully.
    print("Exiting.")

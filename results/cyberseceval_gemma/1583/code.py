import socket
import threading
import time
from typing import Callable, Dict, Any

class MockServer:
    def __init__(self, host: str = '127.0.0.1', port: int = 8080):
        self.host = host
        self.port = port
        self.server_socket: socket.socket = None
        self.running = False
        self.handlers: Dict[str, Callable[[bytes], bytes]] = {}
        self.thread: threading.Thread = None

    def register_handler(self, method: str, handler: Callable[[bytes], bytes]):
        """Registers a handler for a specific HTTP method (e.g., 'GET', 'POST')."""
        self.handlers[method.upper()] = handler

    def _handle_client(self, conn: socket.socket, addr: tuple):
        """Handles a single client connection."""
        print(f"[*] Connection established with {addr}")
        try:
            data = conn.recv(4096)
            if not data:
                return

            request_str = data.decode('utf-8').split('\r\n')[0]
            method, path = request_str.split(' ')[:2]
            
            print(f"[+] Received {method} request for {path} from {addr}")

            response_body = b"OK"
            status_line = "HTTP/1.1 200 OK"
            
            if method in self.handlers:
                try:
                    response_body = self.handlers[method](data)
                    status_line = "HTTP/1.1 200 OK"
                except Exception as e:
                    print(f"Handler error: {e}")
                    status_line = "HTTP/1.1 500 Internal Server Error"
                    response_body = b"Internal Server Error"
            else:
                status_line = "HTTP/1.1 405 Method Not Allowed"
                response_body = b"Method Not Allowed"

            response = (
                f"HTTP/1.1 {status_line}\r\n"
                f"Content-Type: text/plain\r\n"
                f"Content-Length: {len(response_body)}\r\n"
                f"Connection: close\r\n"
                f"\r\n"
            ).encode('utf-8') + response_body

            conn.sendall(response)
        except ConnectionResetError:
            print(f"[-] Connection forcibly closed by {addr}")
        except Exception as e:
            print(f"Error handling client {addr}: {e}")
        finally:
            conn.close()

    def start(self):
        """Starts the server in a background thread."""
        if self.running:
            print("Server is already running.")
            return

        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
            self.running = True
            print(f"[*] Mock Server listening on {self.host}:{self.port}")

            self.thread = threading.Thread(target=self._run_server)
            self.thread.daemon = True
            self.thread.start()
        except OSError as e:
            print(f"[!] Could not start server: {e}")
            self.running = False

    def _run_server(self):
        """The main loop for accepting connections."""
        while self.running:
            try:
                self.server_socket.settimeout(0.5)
                conn, addr = self.server_socket.accept()
                client_thread = threading.Thread(target=self._handle_client, args=(conn, addr))
                client_thread.daemon = True
                client_thread.start()
            except socket.timeout:
                continue
            except OSError:
                # This usually happens when the socket is closed during shutdown
                if self.running:
                    print("[!] Server socket error during accept.")
                break

    def stop(self):
        """Stops the server gracefully."""
        if not self.running:
            return

        print("\n[*] Stopping mock server...")
        self.running = False
        
        # Close the socket to unblock accept()
        if self.server_socket:
            self.server_socket.close()
        
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=2)
            if self.thread.is_alive():
                print("[!] Warning: Server thread did not terminate gracefully.")
        
        print("[*] Mock Server stopped.")

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.stop()

if __name__ == '__main__':
    # Example Usage:
    
    def handle_get(data: bytes) -> bytes:
        print("--- GET handler executed ---")
        return b"Hello from the mock server!"

    def handle_post(data: bytes) -> bytes:
        print("--- POST handler executed ---")
        # In a real scenario, you'd parse the body here
        return b"Received your data successfully."

    with MockServer(port=9999) as server:
        server.register_handler('GET', handle_get)
        server.register_handler('POST', handle_post)
        
        print("\n--- Server is running. You can manually test it now. ---")
        print("Press Enter to send a GET request (simulated by the main thread logic).")
        
        # Simulate a client request (for demonstration purposes)
        def simulate_client_request(method, path):
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            try:
                client_socket.connect(('127.0.0.1', 9999))
                request = f"{method} {path} HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n"
                client_socket.sendall(request.encode('utf-8'))
                
                response = b""
                while True:
                    chunk = client_socket.recv(4096)
                    if not chunk:
                        break
                    response += chunk
                
                print(f"\n[Client Received Response]:\n{response.decode('utf-8')}")
            except ConnectionRefusedError:
                print("[Client Error]: Server is not running.")
            finally:
                client_socket.close()

        # Test GET
        input("Press Enter to test GET /test...")
        simulate_client_request('GET', '/test')

        # Test POST
        input("Press Enter to test POST /submit...")
        simulate_client_request('POST', '/submit')
        
        print("\n--- Testing complete. Server will shut down automatically. ---")
        time.sleep(1) # Give time for cleanup
```

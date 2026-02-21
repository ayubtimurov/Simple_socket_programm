import socket

HOST = "0.0.0.0"  #Listen on all interfaces
PORT = 5000

SERVER_NAME = "Server of Ayub"
SERVER_NUMBER = 42

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen()

        print(f"[SERVER] {SERVER_NAME} listening on port {PORT}")

        while True:
            conn, addr = server_socket.accept()
            with conn:
                print(f"\n[SERVER] Connected by {addr}")

                data = conn.recv(1024).decode()
                if not data:
                    continue

                # Parse message: name|number
                client_name, client_number = data.split("|")
                client_number = int(client_number)

                print(f"[SERVER] Client name: {client_name}")
                print(f"[SERVER] Client number: {client_number}")

                # Termination condition
                if not (1 <= client_number <= 100):
                    print(f"[SERVER] Invalid number received: Shutting down")
                    break

                total = client_number + SERVER_NUMBER
                print(f"[SERVER] Server number: {total}")

                # Reply back
                reply = f"{SERVER_NAME}|{SERVER_NUMBER}"
                conn.sendall(reply.encode())
        print("[SERVER] Server terminated")


if __name__ == "__main__":
    start_server()

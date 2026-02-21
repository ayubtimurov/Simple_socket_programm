import socket

SERVER_HOST = "127.0.0.1"
PORT = 5000

CLIENT_NAME = "Ayub"

def run_client():
    number = int(input("Enter an integer (1-100): "))

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((SERVER_HOST, PORT))

        # Send name and number
        message = f"{CLIENT_NAME}|{number}"
        print(f"[CLIENT] Sending: {message}")
        s.sendall(message.encode())

        # Receive reply
        data = s.recv(1024).decode()
        server_name, server_number = data.split("|")
        server_number = int(server_number)

        print(f"\n[CLIENT] Client name: {CLIENT_NAME}")
        print(f"[CLIENT] Server name: {server_name}")
        print(f"[CLIENT] Client number: {number}")
        print(f"[CLIENT] Server number: {server_number}")
        print(f"[CLIENT] Sum: {number + server_number}")

    print("[CLIENT] Connection closed")

if __name__ == "__main__":
    run_client()

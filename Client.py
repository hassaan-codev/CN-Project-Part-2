import socket
import threading

SERVER_IP = input("Enter server IP: ").strip()
PORT = 5090

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((SERVER_IP, PORT))
    username = input("Enter your username: ").strip()
    client.sendall(username.encode())

    print("\nConnected! Type messages to chat.")
    print("Type /quit to exit.\n")

    def receive_messages():
        while True:
            try:
                message = client.recv(4096)
                if not message:
                    print("\nServer disconnected.")
                    break
                print(message.decode(), end="")
            except OSError:
                break

    threading.Thread(
        target=receive_messages,
        daemon=True
    ).start()

    while True:
        message = input()
        if message.lower() == "/quit":
            break
        client.sendall(message.encode())

except ConnectionError:
    print("Could not connect to server.")

finally:
    client.close()
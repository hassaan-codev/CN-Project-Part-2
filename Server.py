import socket
import threading

HOST = "0.0.0.0"
PORT = 5090

clients = {}
lock = threading.Lock()

def broadcast(message, sender=None):
    with lock:
        for client in list(clients):
            if client != sender:
                try:
                    client.sendall(message.encode())
                except OSError:
                    pass

def handle_client(conn, addr):
    try:
        username = conn.recv(1024).decode().strip()
        with lock:
            clients[conn] = username

        broadcast(f"\n{username} joined the chat!\n")

        while True:
            message = conn.recv(1024).decode()
            if not message:
                break
            broadcast(f"{username}: {message}", conn)

    except (ConnectionError, OSError):
        pass
    finally:
        with lock:
            username = clients.pop(conn, "Unknown")
        conn.close()
        broadcast(f"\n{username} left the chat.\n")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(10)

print(f"Chat server running on port {PORT}")

while True:
    conn, addr = server.accept()
    print("Connected:", addr)
    threading.Thread(
        target=handle_client,
        args=(conn, addr),
        daemon=True
    ).start()
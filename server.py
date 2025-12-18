import socket
import threading

HOST = "127.0.0.1"
PORT = 5566   # make sure client uses same port

clients = {}   # username -> socket
rooms = {}     # room -> list of usernames


def broadcast(message, room):
    for user in rooms.get(room, []):
        try:
            clients[user].send(message.encode())
        except:
            pass


def handle_client(conn, addr):
    try:
        # Ask username
        conn.send("USERNAME".encode())
        username = conn.recv(1024).decode().strip()

        clients[username] = conn

        # Ask room
        conn.send("ROOM".encode())
        room = conn.recv(1024).decode().strip()

        if room not in rooms:
            rooms[room] = []

        rooms[room].append(username)
        for user in rooms[room]:
            if user != username:
                clients[user].send(f"{username} joined the room.".encode())

        # Chat loop
        while True:
            msg = conn.recv(1024).decode()

            if not msg:
                break

            msg = msg.strip()

            if msg.lower() == "exit":
                break

            broadcast(f"{username}: {msg}", room)

    except:
        pass

    # Cleanup
    if username in clients:
        del clients[username]

    if room in rooms and username in rooms[room]:
        rooms[room].remove(username)

    conn.close()
    broadcast(f"{username} left the chat.", room)


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"Server running on {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    start_server()

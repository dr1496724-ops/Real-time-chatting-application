import socket
import threading

HOST = "127.0.0.1"
PORT = 5566


def receive():
    while True:
        try:
            msg = client.recv(1024).decode()
            if msg == "USERNAME":
                client.send(username.encode())
            elif msg == "ROOM":
                client.send(room.encode())
            else:
                print(msg)
        except:
            break


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

username = input("Enter username: ").strip()
room = input("Enter room name: ").strip()

threading.Thread(target=receive, daemon=True).start()

while True:
    try:
        message = input()
    except EOFError:
        break

    message = message.strip()

    if message == "":
        continue   # ignore empty enter

    client.send(message.encode())

    if message.lower() == "exit":
        print("You left the chat.")
        break

client.close()
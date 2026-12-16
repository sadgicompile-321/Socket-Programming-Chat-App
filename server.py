import socket
import threading

host = "127.0.0.1"
port = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

clients = []

print("Server started")
print("Waiting for clients...")

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)

            if not message:
                break

            for c in clients:
                if c != client:
                    c.send(message)

        except:
            break

    if client in clients:
        clients.remove(client)

    client.close()


while True:
    client, address = server.accept()

    print("Client connected")

    clients.append(client)

    t = threading.Thread(target=handle_client, args=(client,))
    t.start()
import socket
import threading

host = "127.0.0.1"
port = 5000


class ChatClient:

    def __init__(self):
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client.connect((host, port))

    def send(self, message):
        self.client.send(message.encode())

    def receive(self, callback):

        def get_message():
            while True:
                try:
                    message = self.client.recv(1024).decode()

                    if message:
                        callback(message)

                except:
                    break

        t = threading.Thread(target=get_message)
        t.daemon = True
        t.start()
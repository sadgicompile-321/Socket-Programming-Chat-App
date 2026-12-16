from layout import ChatLayout
from client import ChatClient


client = ChatClient()

app = ChatLayout("Python Chat Application")


def send_message():
    message = app.entry.get()

    if message:
        app.chat_area.insert("end", "You: " + message + "\n")
        client.send(message)
        app.entry.delete(0, "end")


def receive_message(message):
    app.chat_area.insert("end", "Friend: " + message + "\n")


app.send_button.config(command=send_message)

client.receive(receive_message)

app.run()
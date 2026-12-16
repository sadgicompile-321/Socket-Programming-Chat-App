import tkinter as tk


class ChatLayout:

    def __init__(self, title):
        self.window = tk.Tk()

        self.window.title(title)
        self.window.geometry("500x500")

        self.chat_area = tk.Text(self.window)
        self.chat_area.pack()

        self.entry = tk.Entry(self.window)
        self.entry.pack()

        self.send_button = tk.Button(self.window, text="Send")
        self.send_button.pack()

    def run(self):
        self.window.mainloop()
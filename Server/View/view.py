import tkinter as tk

class ServerView:
    def __init__(self, root, send_callback):
        self.root = root
        self.root.title("Server")

        self.chat = tk.Text(root, state='disabled', width=50, height=20)
        self.chat.pack(padx=10, pady=10)

        self.entry = tk.Entry(root, width=40)
        self.entry.pack(side=tk.LEFT, padx=10, pady=10)

        self.send_btn = tk.Button(root, text="SEND MESSAGE", command=send_callback)
        self.send_btn.pack(side=tk.LEFT)

    def get_input(self):
        return self.entry.get()
    def clear_input(self):
        self.entry.delete(0, tk.END)
    def log(self, msg):
        self.chat.config(state='normal')
        self.chat.insert(tk.END, msg + "\n")
        self.chat.config(state='disabled')
        self.chat.see(tk.END)

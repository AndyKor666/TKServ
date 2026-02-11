import tkinter as tk
from Model.model import ServerModel
from View.view import ServerView
from Controller.controller import ServerController
root = tk.Tk()
model = ServerModel()
view = ServerView(root, None)
controller = ServerController(model, view)
view.send_btn.config(command=controller.send)
root.mainloop()

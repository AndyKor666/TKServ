import tkinter as tk
from Model.model import ClientModel
from View.view import ClientView
from Controller.controller import ClientController
root = tk.Tk()
model = ClientModel()
view = ClientView(root, None)
controller = ClientController(model, view)
view.send_btn.config(command=controller.send)
root.mainloop()

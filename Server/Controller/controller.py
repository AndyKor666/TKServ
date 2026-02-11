import threading

class ServerController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.log("Server waiting for client . . .")
        addr = self.model.wait_client()
        self.view.log(f"Client connected: {addr} :)")

        threading.Thread(target=self.receive_loop, daemon=True).start()

    def send(self):
        msg = self.view.get_input()
        if not msg:
            return
        self.model.send(msg)
        self.view.log("You: " + msg)
        self.view.clear_input()
        if msg.lower() == "exit":
            self.model.close()
            self.view.root.quit()
    def receive_loop(self):
        while True:
            msg = self.model.receive()
            if not msg:
                break
            if msg.lower() == "exit":
                self.view.log("Client left chat :(")
                break
            self.view.log("Client: " + msg)

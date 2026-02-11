import socket

HOST = '127.0.0.1'
PORT = 4000

class ServerModel:
    def __init__(self):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((HOST, PORT))
        self.server.listen(1)
        self.conn = None
        self.addr = None

    def wait_client(self):
        self.conn, self.addr = self.server.accept()
        return self.addr

    def send(self, msg):
        self.conn.send(msg.encode())

    def receive(self):
        data = self.conn.recv(1024)
        return data.decode() if data else None

    def close(self):
        if self.conn:
            self.conn.close()
        self.server.close()

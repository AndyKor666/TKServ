import socket
import time

HOST = '127.0.0.1'
PORT = 4000

class ClientModel:
    def __init__(self):
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        while True:
            try:
                self.client.connect((HOST, PORT))
                break
            except:
                time.sleep(1)
    def send(self, msg):
        self.client.send(msg.encode())
    def receive(self):
        data = self.client.recv(1024)
        return data.decode() if data else None
    def close(self):
        self.client.close()

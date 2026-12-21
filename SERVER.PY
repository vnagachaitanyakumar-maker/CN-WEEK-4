import socket
import os

HOST = '0.0.0.0'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Server is waiting for connection...")

conn, addr = server.accept()

print("Connected to:", addr)

def receive_exact(size):
    data = b''

    while len(data) < size:
        packet = conn.recv(min(4096, size - len(data)))

        if not packet:
            raise ConnectionError("Connection closed")

        data += packet

    return data

try:
    while True:
        header = b''

        while not header.endswith(b'\n'):
            part = conn.recv(1)

            if not part:
                raise ConnectionError("Client disconnected")

            header += part

        command = header.decode().strip()

        if command == "QUIT":
            print("Client disconnected.")
            break

        parts = command.split(' ', 2)

        if parts[0] == "TEXT":
            size = int(parts[1])
            message = receive_exact(size)

            print("Received message:", message.decode())

        elif parts[0] == "FILE":
            filename = os.path.basename(parts[1])
            size = int(parts[2])

            data = receive_exact(size)

            with open("received_" + filename, "wb") as f:
                f.write(data)

            print("File received:", filename)

finally:
    conn.close()
    server.close()
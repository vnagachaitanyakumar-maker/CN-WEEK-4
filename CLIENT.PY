import socket
import os

HOST = '127.0.0.1'
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

print("Connected to server!")

while True:

    print("\n1. Send Text Message")
    print("2. Send File")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':

        message = input("Enter message: ")
        data = message.encode()

        client.sendall(
            ("TEXT " + str(len(data)) + "\n").encode() + data
        )

        print("Message sent successfully!")

    elif choice == '2':

        filename = input("Enter file path: ")

        if os.path.isfile(filename):

            with open(filename, "rb") as f:
                data = f.read()

            name = os.path.basename(filename)

            header = (
                "FILE " + name + " " +
                str(len(data)) + "\n"
            ).encode()

            client.sendall(header + data)

            print("File sent successfully!")

        else:
            print("File not found!")

    elif choice == '3':

        client.sendall(b"QUIT\n")

        print("Disconnected from server.")
        break

    else:
        print("Invalid choice!")

client.close()
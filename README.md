# TCP-Based Client-Server Application for Text and File Transfer

## Project Description

This project implements a TCP-based client-server application using Python socket programming to transfer text messages and files reliably between two systems over a network.

It simulates an organization's internal file-sharing system.

## Technologies Used

- Python 3.6+
- TCP Socket Programming
- VS Code
- Computer Networks

## Project Structure

```text
TCP_File_Transfer/
│
├── server.py
├── client.py
├── screenshots/
│   ├── server.png
│   ├── client.png
│   └── file_transfer.png
│
└── README.md
```

## Features

- Establishes TCP connection between client and server.
- Sends text messages.
- Transfers files between systems.
- Supports network-based communication.
- Uses reliable TCP data transmission.

## Screenshots

### 1. Server Execution

![Server Execution](screenshots/server.png)

### 2. Client Execution

![Client Execution](screenshots/client.png)

### 3. File Transfer

![File Transfer]<img width="975" height="346" alt="image" src="https://github.com/user-attachments/assets/a2ced162-f442-49ab-ba49-bf84771e323e" />


## How to Run

**Step 1: Start the server**

```bash
python server.py
```

**Step 2: Start the client**

Open another terminal:

```bash
python client.py
```

**Step 3: Select an option**

```text
1. Send Text Message
2. Send File
3. Exit
```

**Step 4: Test communication**

Send a text message or select a file to transfer it to the server.

## Concepts Covered

- TCP (Transmission Control Protocol)
- Client-Server Architecture
- Socket Programming
- Connection-Oriented Communication
- File Handling
- Network Communication

## Result

Successfully developed a TCP-based client-server application that transfers text messages and files reliably between two systems.

## Future Enhancements

- Multiple client connections.
- Secure file transfer.
- User authentication.
- File transfer progress indicator.
- Graphical user interface.

## Author

**Chaitanya**  
B.Tech – Computer Science and Engineering

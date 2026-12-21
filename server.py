import socket
import json
import struct
import os

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5000))
server.listen(1)

print("Server is waiting for client...")

conn, addr = server.accept()
print("Connected to:", addr)


def receive_data(conn, size):
    data = b""
    while len(data) < size:
        packet = conn.recv(size - len(data))
        if not packet:
            raise ConnectionError("Connection lost")
        data += packet
    return data


try:
    header_size = struct.unpack("!I", receive_data(conn, 4))[0]
    header = json.loads(receive_data(conn, header_size))

    data = receive_data(conn, header["size"])

    if header["type"] == "text":
        print("Received Text:", data.decode())

    elif header["type"] == "file":
        filename = os.path.basename(header["filename"])

        with open("received_" + filename, "wb") as f:
            f.write(data)

        print("File received successfully!")

finally:
    conn.close()
    server.close()
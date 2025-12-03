import socket, struct

SERVER_IP = "10.168.155.18"
SERVER_PORT = 55565
message = b"test"

with socket.create_connection((SERVER_IP, SERVER_PORT)) as s:
    s.sendall(struct.pack("<I", len(message)) + message)
    try:
        s.settimeout(5)
        resp = s.recv(4096)
        print("Response:", resp)
    except socket.timeout:
        print("No response (server is one-way or busy).")

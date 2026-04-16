import socket

s = socket.socket()
s.bind(("0.0.0.0", 5000))
s.listen(1)

print("Server running...", flush=True)

conn, addr = s.accept()
print("Connected from", addr, flush=True)

while True:
    data = conn.recv(1024)
    if not data:
        break
    print("Received:", data.decode(), flush=True)
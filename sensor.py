import socket
import time

time.sleep(5)

s = socket.socket()
s.connect(("server", 5000))

while True:
    msg = "Temperature: 25C"
    s.send(msg.encode())
    time.sleep(2)
import socket

s = socket.socket()

# Fix port reuse error
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

s.bind(('0.0.0.0', 12345))
s.listen(1)

print("🚗 Vehicle Ready...")

while True:
    conn, addr = s.accept()
    msg = conn.recv(1024).decode()
    
    print("🚨 ALERT RECEIVED:", msg)

    # Optional sound
    try:
        import winsound
        winsound.Beep(1000, 500)
    except:
        pass
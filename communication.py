import socket

def send_alert():
    try:
        s = socket.socket()
        s.connect(('127.0.0.1', 12345))
        s.send(b"ALERT: Pedestrian Crossing")
        s.close()
    except:
        print("⚠️ Could not send alert")
import socket

localhost = "127.0.0.1"

for port in range(1,1001):
    try:
        scan = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        scan.connect((localhost, port))
        scan.settimeout(1)
        print("Listening on port: ", port, ": OPEN")
        scan.close()
    except ConnectionRefusedError:
        print("Listening on port", port, ": CLOSE")


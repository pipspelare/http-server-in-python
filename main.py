import socket
from server import main

HOST = "localhost"
PORT = 9091

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_sock.bind((HOST, PORT))

server_sock.listen(5)

print(f"listening on http://{HOST}:{PORT}")

if __name__ == '__main__':
    main(server_sock, HOST, PORT)

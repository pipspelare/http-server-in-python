import socket
from server import main
import static


server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_sock.bind((static.SERVER_HOST, static.SERVER_PORT))

server_sock.listen(5)

print(f"listening on http://{static.SERVER_HOST}:{static.SERVER_PORT}")

if __name__ == '__main__':
    main(server_sock, static.SERVER_HOST, static.SERVER_PORT)

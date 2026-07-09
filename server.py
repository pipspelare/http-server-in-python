import socket
from processing import request_processing as req_proc

HOST = "localhost"
PORT = 9091

contents_served, status_code, response_headers, response = str(), str(), str(), str()

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_sock.bind((HOST, PORT))

server_sock.listen(5)

print(f"listening on {HOST}:{PORT}")

while True:
    try:
        client_socket, client_address = server_sock.accept()
        request = client_socket.recv(1500).decode()

        print(f"Got a request from {client_socket}, \nAddress: {client_address}\n")
        print(f"REQUEST::::::::\n\n{request}")

        headers = req_proc.split_headers(request)
        method, path = req_proc.get_method_and_path(headers)
        print(method, path)

        contents_served, status_code, response_headers = req_proc.define_contents_served(
                                                            path,
                                                            method,
                                                            status_code,
                                                            response_headers)

        response = req_proc.define_response_headers(status_code,
                                                    contents_served,
                                                    response,
                                                    response_headers)
        client_socket.sendall(response.encode())
        client_socket.close()

        response = ""
        response_headers = ""
    except KeyboardInterrupt:
        print("\nQuitting peacefully...")
        quit()

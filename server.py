from processing import request_processing as req_proc


def main(server_sock, HOST, PORT):
    while True:
        try:
            client_socket, client_address = server_sock.accept()
            request = client_socket.recv(1500).decode()

            status_code, response_headers, response = "", "", b""

            print(f"Got a request from {client_address}\n")
            print(f"REQUEST::::::::\n\n{request}")

            request_headers = req_proc.split_headers(request)
            method, path = req_proc.get_method_and_path(request_headers)
            codec = req_proc.define_codec(path)

            contents_served, status_code, codec = req_proc.define_contents_served(path,
                                                                                  method,
                                                                                  status_code,
                                                                                  codec)

            response_headers = req_proc.define_response_headers(status_code,
                                                                codec,
                                                                path)

            response = response_headers.encode() + contents_served

            client_socket.sendall(response)
            client_socket.close()

            response = ""
            response_headers = ""

        except KeyboardInterrupt:
            print("\n\nQuitting peacefully...")
            quit()

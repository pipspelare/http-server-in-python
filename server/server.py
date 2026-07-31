from processing import request_processing as req_proc
from processing import default_response
import urllib3
import static
import requests


def main(server_sock, HOST, PORT):
    while True:
        try:
            client_socket, client_address = server_sock.accept()
            request = client_socket.recv(1500).decode()

            status_code, response_headers, response = "", "", b""

            print(f"Got a request from {client_address}\n")
            print(f"REQUEST::::::::\n\n{request}\n\n")

            request_headers = req_proc.split_headers(request)
            method, path = req_proc.get_method_and_path(request_headers)
            body = req_proc.get_body(request)
            codec = req_proc.define_codec(path)

            if body and (method != 'POST' and method != 'PUT' and method != 'PATCH'):

                reason = f"<center>Can't process body in {method} request</center></body></html>"
                default_response.send_400(method, client_socket, reason)
                continue

            if not body and (method == 'POST' or method == 'PUT' or method == 'PATCH'):

                reason = f"<center>Can't process {method} request with no body</center></body></html>"
                default_response.send_400(method, client_socket, reason)
                continue

            if method == 'TRACE':
                default_response.send_TRACE_response(method, client_socket, request)
                continue

            if (len(path) >= 4) and (path[0:4] == '/api'):
                headers = {"Content-Type": "application/json"}
                try:
                    match (method):

                        case "GET":
                            response = requests.get(f"{static.BACKEND}{path}")
                            status = response.status_code
                            response = response.text
                            default_response.send_JSON(method, client_socket,
                                                       response.encode(), status)
                            continue

                        case "POST":
                            response = requests.post(f"{static.BACKEND}{path}",
                                                     headers=headers,
                                                     data=body.encode())

                            default_response.send_JSON(method, client_socket,
                                                       response.content, response.status_code)
                            continue

                        case "PUT":
                            response = requests.put(f"{static.BACKEND}{path}",
                                                    headers=headers,
                                                    data=body.encode())

                            default_response.send_JSON(method, client_socket,
                                                       response.content, response.status_code)
                            continue

                        case "PATCH":
                            response = requests.patch(f"{static.BACKEND}{path}",
                                                      headers=headers,
                                                      data=body)

                            default_response.send_JSON(method, client_socket,
                                                       response.content, response.status_code)
                            continue

                        case "HEAD":
                            response = requests.head(f"{static.BACKEND}{path}", data=body).text
                            continue

                        case "OPTIONS":
                            response = requests.options(f"{static.BACKEND}{path}", data=body).text
                            continue

                        case "DELETE":
                            response = requests.delete(f"{static.BACKEND}{path}").text

                            default_response.send_JSON(method, client_socket,
                                                       response.encode(), response.status_code)
                            continue

                        case _:
                            reason = f"<center>This API can't process {method} request"
                            default_response.send_405(method, client_socket, reason)
                            continue

                except (ConnectionRefusedError,
                        urllib3.exceptions.NewConnectionError,
                        urllib3.exceptions.MaxRetryError,
                        requests.exceptions.ConnectionError):

                    print("Backend is dEaD")
                    reason = "<center>Backend is down</center></body></html>"
                    default_response.send_500(method, client_socket, reason)
                    continue

            contents_served, status_code, codec = req_proc.define_contents_served(path,
                                                                                  method,
                                                                                  status_code,
                                                                                  codec)

            response_headers = req_proc.define_response_headers(status_code,
                                                                codec)

            response = response_headers.encode() + contents_served

            client_socket.sendall(response)
            client_socket.close()

        except KeyboardInterrupt:
            print("\n\nQuitting ...\n")
            quit()

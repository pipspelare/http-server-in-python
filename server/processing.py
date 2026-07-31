import static

CRLF = "\r\n"


class request_processing:

    def split_headers(req):
        return req.split(CRLF)

    def get_method_and_path(headers):
        first_line = headers[0].split(" ")
        return first_line[0], first_line[1]

    def define_codec(path):
        if path == '/':
            return "server_defined_root"

        if '.' not in path:
            return "server_defined_plain"

        path_list = list(path)
        path_list.reverse()
        codec = []

        for i in range(len(path_list)):
            if path_list[i] == '.':
                break
            codec.append(path_list[i])

        codec.reverse()
        codec = "".join(codec)
        return codec

    def get_body(req):
        index = int()
        temp_lst = ['a', 'a', 'a']
        match = CRLF*2

        for idx, value in enumerate(req):
            temp_lst.append(value)
            if "".join(temp_lst[-4:]) == match:
                index += idx + 1
                break
        return req[index:]

    def define_contents_served(path,
                               method,
                               status_code,
                               codec):

        if method not in static.HTTP_METHODS:
            content_served = (static.DEFAULT_405 + "</body></html>").encode()
            codec = "html"
            status_code = "Method Not Allowed"
            return content_served, status_code, codec

        try:
            if codec in static.BINARY:
                served_file = open(f"www/{path}", "rb")
                content_served = served_file.read()
            elif codec == "server_defined_root":
                served_file = open("www/index.html")
                content_served = served_file.read().encode()
            else:
                served_file = open(f"www/{path}")
                content_served = served_file.read().encode()

            served_file.close()
            status_code = "OK"
            return content_served, status_code, codec

        except FileNotFoundError:
            content_served = static.DEFAULT_404.encode()
            status_code = "Not Found"
            codec = "html"
            return content_served, status_code, codec

        except IsADirectoryError:
            content_served = static.DEFAULT_403.encode()
            status_code = "Forbidden"
            codec = "html"
            return content_served, status_code, codec

    def define_response_headers(status, codec):
        response_headers = []

        try:
            response_headers.append(f"Content-Type: {static.CODECS[codec]}{CRLF}")

        except KeyError:
            codec = "html"
            response_headers.append(f"Content-Type: {static.CODECS[codec]}{CRLF}")

        response_headers.append(f"Server: andatra{CRLF}")
        response_headers.append(f"HTTP/1.1 {static.STATUS_SWITCHES[status]} {status}{CRLF}")
        response_headers.reverse()
        response_headers.append(CRLF)

        return "".join(response_headers)


class default_response(request_processing):

    def send_400(method, client_socket, reason):
        status_code = ""
        codec = 'html'
        status_code = "Bad Request"

        response_headers = request_processing.define_response_headers(status_code,
                                                                      codec)

        response = response_headers.encode() + (static.DEFAULT_400 + reason).encode()
        client_socket.sendall(response)
        client_socket.close()

    def send_500(method, client_socket, reason):
        status_code = ""
        codec = 'html'
        status_code = "Internal Server Error"

        response_headers = request_processing.define_response_headers(status_code,
                                                                      codec)

        response = response_headers.encode() + (static.DEFAULT_500 + reason).encode()
        client_socket.sendall(response)
        client_socket.close()

    def send_405(method, client_socket, reason):
        status_code = ""
        codec = 'html'
        status_code = "Method Not Allowed"

        response_headers = request_processing.define_response_headers(status_code,
                                                                      codec)

        response = response_headers.encode() + (static.DEFAULT_405 + reason).encode()
        client_socket.sendall(response)
        client_socket.close()

    def send_TRACE_response(method, client_socket, request):
        codec = 'message'
        status_code = "OK"

        response_headers = request_processing.define_response_headers(status_code,
                                                                      codec)

        response = response_headers.encode() + request.encode()
        client_socket.sendall(response)
        client_socket.close()

    def send_JSON(method, client_socket, json, status):
        codec = 'json'
        # validate json
        status_code = static.STATUS_SWITCHES_REVERSE[status]
        response_headers = request_processing.define_response_headers(status_code,
                                                                      codec)
        response = response_headers.encode() + json
        client_socket.sendall(response)
        client_socket.close()

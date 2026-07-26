import static

CRLF = "\r\n"


class request_processing:

    def split_headers(req):
        return req.split('\n')

    def get_method_and_path(headers):
        first_line = headers[0].split(" ")
        return first_line[0], first_line[1]

    def define_codec(path):
        if path == '/':
            return "root"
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

    def define_contents_served(path: str,
                               method: str,
                               status_code: str,
                               codec: str):

        if method not in static.HTTP_METHODS:
            served_file = open("www/html/405.html")
            content_served = served_file.read().encode()
            served_file.close()
            codec = "html"
            status_code = "Method Not Allowed"
            return content_served, status_code, codec

        try:
            if codec in static.BINARY:
                served_file = open(f"www/{path}", "rb")
                content_served = served_file.read()
            elif codec == "root":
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
            served_file = open("www/html/403.html")
            content_served = served_file.read().encode()
            status_code = "Forbidden"
            codec = "html"
            return content_served, status_code, codec

    def define_response_headers(status, codec, path):
        response_headers = []

        try:
            response_headers.append(f"Content-Type: {static.CODECS[codec]}{CRLF}")

        except KeyError:
            codec = "html"
            response_headers.append(f"Content-Type: {static.CODECS[codec]}{CRLF}")

        response_headers.append(f"HTTP/1.1 {static.STATUS_SWITCHES[status]} {status}{CRLF}")
        response_headers.reverse()
        response_headers.append(CRLF)

        return "".join(response_headers)

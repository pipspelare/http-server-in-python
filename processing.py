CRLF = "\r\n"

status_code_switches = {"OK": "200",
                        "Found": "302",
                        "Bad Request": "400",
                        "Not Found": "404",
                        "Method Not Allowed": "405",
                        "Server Error": "500"}
HTTP_METHODS = ("GET",
                "POST",
                "PUT",
                "DELETE",
                "HEAD",
                "OPTIONS",
                "CONNECT",
                "TRACE",
                "PATCH")


class request_processing:

    def split_headers(req):
        return req.split('\n')

    def get_method_and_path(headers):
        first_line = headers[0].split(" ")
        return first_line[0], first_line[1]

    def define_contents_served(path: str,
                               method: str,
                               status_code: str,
                               response_headers) -> str | str:

        if method not in HTTP_METHODS:
            served_file = open("html/405.html")
            content_served = served_file.read()
            served_file.close()
            status_code = "Method Not Allowed"
            return content_served, status_code, response_headers

        if path == "/favicon.ico":
            status_code = "Found"
            response_headers += "Location: http://onlinefavicon.com/icons/82/1413825682-6361.ico"
            content_served = ""
            return content_served, status_code, response_headers

        try:
            served_file = open(f"html{path}")
            content_served = served_file.read()
            served_file.close()
            status_code = "OK"
            return content_served, status_code, response_headers

        except FileNotFoundError:
            served_file = open("html/404.html")
            content_served = served_file.read()
            served_file.close()
            status_code = "Not Found"
            return content_served, status_code, response_headers

        except IsADirectoryError:
            content_served = ""
            status_code = "Found"
            response_headers += "Location: /index.html"
            return content_served, status_code, response_headers

    def define_response_headers(status, content, response, response_headers):
        response += f"HTTP/1.1 {status_code_switches[status]} {status}{CRLF}"
        if response_headers:
            response += f"{response_headers}{CRLF}{CRLF}"
        else:
            response += CRLF
        response += content
        return response

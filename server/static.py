import os

STATUS_SWITCHES = {"OK": "200",
                   "Created": "201",
                   "No Content": "204",
                   "Found": "302",
                   "Permanent Redirect": "308",
                   "Bad Request": "400",
                   "Forbidden": "403",
                   "Not Found": "404",
                   "Method Not Allowed": "405",
                   "Unprocessable Entity": "422",
                   "Internal Server Error": "500"
                   }

STATUS_SWITCHES_REVERSE = {200: "OK",
                           201: "Created",
                           204: "No Content",
                           302: "Found",
                           308: "Permanent Redirect",
                           400: "Bad Request",
                           403: "Forbidden",
                           404: "Not Found",
                           405: "Method Not Allowed",
                           422: "Unprocessable Entity",
                           500: "Internal Server Error"}


HTTP_METHODS = ("GET",
                "POST",
                "PUT",
                "DELETE",
                "HEAD",
                "OPTIONS",
                "CONNECT",
                "TRACE",
                "PATCH")

CODECS = {"html": "text/html",
          "css": "text/css",
          "jpg": "image/jpeg",
          "png": "image/png",
          "svg": "image/svg+xml",
          "webp": "image/webp",
          "avif": "image/avif",
          "mp3": "audio/mpeg",
          "ico": "image/x-icon",
          "json": "application/json",
          "xml": "application/xml",
          "js": "text/javascript",
          "message": "message/http",
          "server_defined_plain": "text/plain",
          "server_defined_root": "text/html"}

BINARY = ("jpg", "jpeg", "png", "ico", "mp3", "avif", "webp")

DEFAULT_404 = """
        <html><head><title>404 Not Found</title></head>
        <body> <center><h1>404 Not Found</h1></center>
        <b><hr><center>ANDATRA</center></b>
        </body>
        </html>
"""

DEFAULT_400 = """
        <html>
        <head><title>400 Bad Request</title></head>
        <body>
        <center><h1>400 Bad Request</h1></center>
        <b><hr><center>ANDATRA</center></b>
"""

DEFAULT_403 = """
        <html>
        <head><title>Forbidden</title></head>
        <body>
        <center><h1>403 Forbidden</h1></center>
        <b><hr><center>ANDATRA</center></b>
        </body>
        </html>
"""

DEFAULT_405 = """
        <html>
        <head><title>Method does not exist</title></head>
        <body>
        <center><h1>405 Method Not allowed</h1></center>
        <b><hr><center>ANDATRA</center></b>
"""

DEFAULT_500 = """
        <html>
        <head><title>Server caught an exception</title></head>
        <body>
        <center><h1>500 Server Error</h1></center>
        <b><hr><center>ANDATRA</center></b>
"""

BACKEND = os.getenv("BACKEND_URL")

SERVER_HOST = "0.0.0.0"
SERVER_PORT = 9091

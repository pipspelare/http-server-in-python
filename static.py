STATUS_SWITCHES = {"OK": "200",
                   "Found": "302",
                   "Permanent Redirect": "308",
                   "Bad Request": "400",
                   "Forbidden": "403",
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

CODECS = {"html": "text/html",
          "css": "text/css",
          "jpg": "image/jpeg",
          "mp3": "audio/mpeg",
          "ico": "image/x-icon",
          "json": "application/json",
          "xml": "application/xml",
          "js": "text/javascript",
          "root": "text/html"}

BINARY = ("jpg", "jpeg", "png", "ico", "mp3")

DEFAULT_404 = "<html><head><title>404 Not Found</title></head><body> <center><h1>404 Not Found</h1></center> <hr><center>python-http-server-nullterminator</center> </body> </html>"

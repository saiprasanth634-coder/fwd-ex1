from http.server import HTTPServer, BaseHTTPRequestHandler
content = """

<html>
<head>
    <title>TCP/IP Model</title>
</head>
<body>

<h1>TCP/IP Model</h1>

<h2>1. Application Layer</h2>
<h2>2. Transport Layer</h2>
<h2>3. Internet Layer</h2>
<h2>4. Network Access Layer</h2>

</body>
</html>


"""
class myhandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("request received")
        self.send_response(200)
        self.send_header('content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(content.encode())
server_address = ('',880)
httpd = HTTPServer(server_address,myhandler)
print("my webserver is running...")
httpd.serve_forever()
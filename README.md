# EX01 Developing a Simple Webserver
## Date:28-11-2026
## REG NO:26019095

## AIM:
To develop a simple webserver to serve html pages and display the list of protocols in TCP/IP Protocol Suite.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
~~~

from http.server import HTTPServer, BaseHTTPRequestHandler
content = """


<!DOCTYPE html>
<html>
<head>
    <title>TCP/IP Model</title>
</head>
<body>

<h2 align="center">TCP/IP Model</h2>

<table border="1" cellpadding="10" cellspacing="0" align="center">
    <tr>
        <th>Layer No</th>
        <th>Layer Name</th>
        <th>Function</th>
    </tr>

    <tr>
        <td>1</td>
        <td>Application Layer</td>
        <td>Provides services to users.</td>
    </tr>

    <tr>
        <td>2</td>
        <td>Transport Layer</td>
        <td>Provides data delivery.</td>
    </tr>

    <tr>
        <td>3</td>
        <td>Internet Layer</td>
        <td>Handles IP addressing and routing.</td>
    </tr>

    <tr>
        <td>4</td>
        <td>Network Access Layer</td>
        <td>Transfers data through the network.</td>
    </tr>
</table>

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
~~~


## OUTPUT:

<img width="1902" height="960" alt="Screenshot 2026-12-01 142015" src="https://github.com/user-attachments/assets/d20a41a3-4ead-4028-89f0-06dba3f9e4ac" />

<img width="1912" height="1007" alt="Screenshot 2026-12-01 142603" src="https://github.com/user-attachments/assets/4f950e81-40b3-4e96-9a40-a27db994a4a4" />


## RESULT:
The program for implementing simple webserver is executed successfully.


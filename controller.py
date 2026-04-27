from http.server import BaseHTTPRequestHandler, HTTPServer
import model

class MyHandler(BaseHTTPRequestHandler):

    def do_POST(self):
        data = self.rfile.read(int(self.headers['Content-Length'])).decode()

        if self.path == "/add":
            model.add_record(data)
            response = "Added"
        elif self.path == "/delete":
            model.delete_record(data)
            response = "Deleted"

        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(response.encode())

    def do_GET(self):
        if self.path == "/view":
            records = model.get_records()
            self.send_response(200)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(records.encode())

HTTPServer(("localhost", 8000), MyHandler).serve_forever()
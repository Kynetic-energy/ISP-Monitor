from pathlib import Path
import csv_manager
import http.server
import json
import logging

PROJECT_DIR = Path(__file__).resolve().parent
TEMPLATE_DIR = PROJECT_DIR / "templates"
STATIC_DIR = PROJECT_DIR / "static"

class RequestHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        
        if self.path == "/":
            
            try:
                with open(TEMPLATE_DIR / "index.html", mode="r") as file:
                    code = file.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(code.encode("utf-8"))
            except FileNotFoundError:
                self.send_response(500)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.end_headers()
                self.wfile.write(b"Dashboard template unavailable")
                logging.exception("Dashboard template unavailable")
        elif self.path == "/api/current":
            try:
                data = csv_manager.read_csv()
            except OSError:
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                output = json.dumps({"error": "Could not read ISP history"})
                self.wfile.write(output.encode("utf-8"))
                logging.exception("Could not read ISP history")
                return
            output = None
            for i in data[::-1]:
                if i["Event"] == "Current":
                    output = i
                    break
            if output is not None:
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                output = json.dumps(output)
                self.wfile.write(output.encode("utf-8"))
            else:
                self.send_response(404)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                output = {"error": "No current record found"}
                output = json.dumps(output)
                self.wfile.write(output.encode("utf-8"))

        elif self.path == "/api/history":
            try:
                data = csv_manager.read_csv()
            except OSError:
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                output = json.dumps({"error": "Could not read ISP history"})
                self.wfile.write(output.encode("utf-8"))
                logging.exception("Could not read ISP history")
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            output = json.dumps(data)
            self.wfile.write(output.encode("utf-8"))

        elif self.path == "/static/style.css":
            try:
                with open(STATIC_DIR / "style.css", mode="r") as file:
                    code = file.read()
                    
                self.send_response(200)
                self.send_header("Content-Type", "text/css; charset=utf-8")
                self.end_headers()
                self.wfile.write(code.encode("utf-8"))
            except FileNotFoundError:
                self.send_response(500)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.end_headers()
                self.wfile.write(b"Stylesheet unavailable")
                logging.exception("Stylesheet unavailable")
            
        elif self.path == "/static/script.js":
            try:
                with open(STATIC_DIR / "script.js", mode="r") as file:
                    code = file.read()
                    
                self.send_response(200)
                self.send_header("Content-Type", "text/javascript; charset=utf-8")
                self.end_headers()
                self.wfile.write(code.encode("utf-8"))
            except FileNotFoundError:
                self.send_response(500)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.end_headers()
                self.wfile.write(b"Dashboard script unavailable")
                logging.exception("Dashboard script unavailable")

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Unknown route")

    def do_POST(self):
        if self.path == "/api/stop":
            self.server.stop_event.set()

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            self.wfile.write(b'{"message": "Shutdown requested"}')

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Unknown route")

    def log_message(self, format, *args):
        pass

class MonitorHTTPServer(http.server.HTTPServer):
    def handle_error(self, request, client_address):
        logging.exception(
            "HTTP server error from client %s",
            client_address
        )

def create_server(stop_event):
    server = MonitorHTTPServer(("127.0.0.1", 8000), RequestHandler)
    server.stop_event = stop_event
    return server


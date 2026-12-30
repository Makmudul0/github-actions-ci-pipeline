import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

VERSION = os.environ.get("APP_VERSION", "1.0.0")


def health():
    return {"status": "ok", "version": VERSION}


def add_numbers(a, b):
    return {"a": a, "b": b, "result": a + b}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self.send_json(200, health())
        elif parsed.path == "/version":
            self.send_json(200, {"version": VERSION})
        elif parsed.path == "/add":
            query = parse_qs(parsed.query)
            try:
                a = float(query["a"][0])
                b = float(query["b"][0])
            except (KeyError, IndexError, ValueError):
                self.send_json(400, {"error": "give a and b as numbers"})
                return
            self.send_json(200, add_numbers(a, b))
        else:
            self.send_json(404, {"error": "not found"})

    def send_json(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"listening on port {port}")
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

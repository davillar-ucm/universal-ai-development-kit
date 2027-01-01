import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from . import config
from .service import BookingError, bookings_on, create_booking, daily_revenue
from .store import Store

INDEX = Path(__file__).parent.parent / "static" / "index.html"


def make_handler(store):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            url = urlparse(self.path)
            day = parse_qs(url.query).get("day", [""])[0]
            if url.path == "/":
                self.reply(200, INDEX.read_bytes(), "text/html; charset=utf-8")
            elif url.path == "/bookings":
                self.run(lambda: bookings_on(store, day))
            elif url.path == "/reports/daily":
                if not config.ADMIN_TOKEN:
                    self.send_json(503, {"error": "Reports are not configured"})
                elif self.headers.get("Authorization") != f"Bearer {config.ADMIN_TOKEN}":
                    self.send_json(401, {"error": "Not allowed"})
                else:
                    self.run(lambda: daily_revenue(store, day))
            else:
                self.send_json(404, {"error": "Not found"})

        def do_POST(self):
            channels = {"/bookings": "web", "/partner/bookings": "partner"}
            channel = channels.get(urlparse(self.path).path)
            if channel is None:
                self.send_json(404, {"error": "Not found"})
                return
            length = int(self.headers.get("Content-Length") or 0)
            try:
                data = json.loads(self.rfile.read(length))
            except ValueError:
                self.send_json(400, {"error": "Body must be JSON"})
                return
            self.run(lambda: create_booking(store, data, channel), status=201)

        def run(self, action, status=200):
            try:
                self.send_json(status, action())
            except BookingError as error:
                self.send_json(error.status, {"error": str(error)})
            except ValueError:
                self.send_json(400, {"error": "Day must be YYYY-MM-DD"})

        def send_json(self, status, body):
            self.reply(status, json.dumps(body).encode(), "application/json")

        def reply(self, status, body, content_type):
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    return Handler


def serve(port=8000):
    store = Store(config.DB_PATH)
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler(store))
    print(f"Bookings on http://localhost:{port}")
    server.serve_forever()
